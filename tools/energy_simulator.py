#!/usr/bin/env python3
"""Chronological, screening-level home energy resilience simulator.

Input CSV columns:
timestamp,load_kwh,pv_kwh,grid_available,critical_load_kwh
Optional: scenario (e.g. winter/summer). One row is one equal-duration interval.
No third-party packages. This is not an electrical design or certification tool.
"""
from __future__ import annotations
import argparse, csv, json, sys, tempfile
from collections import defaultdict
from dataclasses import dataclass, asdict
from pathlib import Path

@dataclass
class Config:
    battery_kwh: float
    initial_soc: float = 1.0
    minimum_soc: float = 0.15
    charge_efficiency: float = 0.95
    discharge_efficiency: float = 0.95
    max_charge_kw: float = 5.0
    max_discharge_kw: float = 5.0
    interval_hours: float = 0.25

def number(row, key, default=None):
    raw = row.get(key, "")
    if raw == "" and default is not None:
        return float(default)
    return float(raw)

def load_rows(path: Path):
    with path.open(newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        required = {"timestamp", "load_kwh", "pv_kwh", "grid_available", "critical_load_kwh"}
        missing = required - set(reader.fieldnames or [])
        if missing:
            raise ValueError("Missing CSV columns: " + ", ".join(sorted(missing)))
        rows = list(reader)
    if not rows:
        raise ValueError("Input CSV has no data rows")
    for i, r in enumerate(rows, 1):
        load = number(r, "load_kwh")
        pv = number(r, "pv_kwh")
        critical = number(r, "critical_load_kwh")
        grid = number(r, "grid_available")
        if min(load, pv, critical) < 0:
            raise ValueError(f"Row {i}: energy values cannot be negative")
        if critical > load + 1e-9:
            raise ValueError(f"Row {i}: critical_load_kwh cannot exceed load_kwh")
        if grid not in (0, 1):
            raise ValueError(f"Row {i}: grid_available must be 0 or 1")
    return rows

def simulate(rows, cfg: Config):
    if cfg.battery_kwh <= 0 or cfg.interval_hours <= 0:
        raise ValueError("battery_kwh and interval_hours must be positive")
    if not (0 <= cfg.minimum_soc < cfg.initial_soc <= 1):
        raise ValueError("Require 0 <= minimum_soc < initial_soc <= 1")
    if not (0 < cfg.charge_efficiency <= 1 and 0 < cfg.discharge_efficiency <= 1):
        raise ValueError("Efficiencies must be in (0, 1]")
    if cfg.max_charge_kw < 0 or cfg.max_discharge_kw < 0:
        raise ValueError("Power limits cannot be negative")

    soc = cfg.battery_kwh * cfg.initial_soc
    floor = cfg.battery_kwh * cfg.minimum_soc
    totals = defaultdict(float)
    steps = []
    peak_unmet_critical_kw = 0.0

    for r in rows:
        load = number(r, "load_kwh")
        critical = number(r, "critical_load_kwh")
        pv = number(r, "pv_kwh")
        grid = int(number(r, "grid_available"))
        # Serve critical energy first from PV, then discretionary load.
        pv_to_critical = min(pv, critical)
        critical_left = critical - pv_to_critical
        pv_left = pv - pv_to_critical
        discretionary = load - critical
        pv_to_discretionary = min(pv_left, discretionary)
        pv_surplus = max(0.0, pv_left - pv_to_discretionary)
        critical_unmet = 0.0
        total_unmet = 0.0
        battery_out = 0.0
        battery_in = 0.0

        if grid:
            # Grid covers all residual demand; PV surplus may charge battery.
            surplus = pv_surplus
            charge_limit = cfg.max_charge_kw * cfg.interval_hours
            battery_in = min(surplus, charge_limit, max(0.0, cfg.battery_kwh - soc) / cfg.charge_efficiency)
            soc += battery_in * cfg.charge_efficiency
            totals["grid_import_kwh"] += max(0.0, critical_left + discretionary - pv_to_discretionary)
        else:
            residual_critical = critical_left
            residual_discretionary = discretionary - pv_to_discretionary
            demand = residual_critical + residual_discretionary
            discharge_limit = cfg.max_discharge_kw * cfg.interval_hours
            available = min(max(0.0, soc - floor), discharge_limit * cfg.discharge_efficiency)
            battery_out = min(demand, available)
            soc -= battery_out / cfg.discharge_efficiency
            remaining = max(0.0, demand - battery_out)
            critical_served_by_battery = min(residual_critical, battery_out)
            critical_unmet = max(0.0, residual_critical - critical_served_by_battery)
            total_unmet = remaining
            peak_unmet_critical_kw = max(peak_unmet_critical_kw, critical_unmet / cfg.interval_hours)
            totals["outage_intervals"] += 1
            totals["unmet_critical_kwh"] += critical_unmet
            totals["unmet_total_kwh"] += total_unmet
            totals["battery_discharge_kwh"] += battery_out
            # Any PV remaining after serving all loads can recharge storage during an outage.
            charge_limit = cfg.max_charge_kw * cfg.interval_hours
            battery_in = min(pv_surplus, charge_limit, max(0.0, cfg.battery_kwh - soc) / cfg.charge_efficiency)
            soc += battery_in * cfg.charge_efficiency
        totals["pv_kwh"] += pv
        totals["load_kwh"] += load
        totals["critical_load_kwh"] += critical
        totals["battery_charge_kwh"] += battery_in
        steps.append({
            "timestamp": r["timestamp"], "scenario": r.get("scenario", ""),
            "soc_kwh": round(soc, 5), "grid_available": grid,
            "unmet_critical_kwh": round(critical_unmet, 5),
            "unmet_total_kwh": round(total_unmet, 5),
            "battery_charge_kwh": round(battery_in, 5),
            "battery_discharge_kwh": round(battery_out, 5)
        })
    totals["final_soc_kwh"] = soc
    totals["minimum_soc_kwh"] = floor
    totals["final_soc_fraction"] = soc / cfg.battery_kwh
    totals["peak_unmet_critical_kw"] = peak_unmet_critical_kw
    totals["rows"] = len(rows)
    totals["critical_service_met"] = totals["unmet_critical_kwh"] <= 1e-9
    return dict(totals), steps

def run_self_tests():
    cfg = Config(battery_kwh=4, initial_soc=1, minimum_soc=0.25,
                 max_charge_kw=10, max_discharge_kw=10, interval_hours=1)
    rows = [
        {"timestamp":"t1","load_kwh":"1","pv_kwh":"0","grid_available":"0","critical_load_kwh":"1"},
        {"timestamp":"t2","load_kwh":"1","pv_kwh":"0","grid_available":"0","critical_load_kwh":"1"},
        {"timestamp":"t3","load_kwh":"1","pv_kwh":"0","grid_available":"1","critical_load_kwh":"1"}
    ]
    summary, _ = simulate(rows, cfg)
    assert summary["unmet_critical_kwh"] < 1e-9, summary
    assert summary["outage_intervals"] == 2, summary
    assert summary["final_soc_kwh"] < 4, summary
    assert abs(summary["battery_discharge_kwh"] - 2.0) < 1e-9, summary
    assert abs(summary["grid_import_kwh"] - 1) < 1e-9, summary

    pv_rows = [{"timestamp":"pv","load_kwh":"0.5","pv_kwh":"1.0",
                "grid_available":"0","critical_load_kwh":"0.3"}]
    pv_cfg = Config(battery_kwh=4, initial_soc=0.5, minimum_soc=0.25, max_charge_kw=10, max_discharge_kw=10, interval_hours=1)
    pv_summary, _ = simulate(pv_rows, pv_cfg)
    assert abs(pv_summary["battery_charge_kwh"] - 0.5) < 1e-9, pv_summary

    invalid_cases = [
        ("negative energy", "t1,-1,0,0,0"),
        ("critical exceeds total", "t1,1,0,0,2"),
        ("invalid grid flag", "t1,1,0,2,0")
    ]
    with tempfile.TemporaryDirectory() as tmp:
        for index, (label, data_row) in enumerate(invalid_cases):
            path = Path(tmp) / f"bad-{index}.csv"
            path.write_text(
                "timestamp,load_kwh,pv_kwh,grid_available,critical_load_kwh\\n"
                + data_row + "\\n", encoding="utf-8"
            )
            try:
                load_rows(path)
            except ValueError:
                pass
            else:
                raise AssertionError(f"{label} validation failed")

    print("SELF-TEST PASS: outage discharge, grid import, PV charging during outage, negative-energy/critical-load/grid-flag CSV validation")

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("csv_file", nargs="?", type=Path)
    p.add_argument("--battery-kwh", type=float, default=10.0)
    p.add_argument("--initial-soc", type=float, default=1.0)
    p.add_argument("--minimum-soc", type=float, default=0.15)
    p.add_argument("--charge-efficiency", type=float, default=0.95)
    p.add_argument("--discharge-efficiency", type=float, default=0.95)
    p.add_argument("--max-charge-kw", type=float, default=5.0)
    p.add_argument("--max-discharge-kw", type=float, default=5.0)
    p.add_argument("--interval-hours", type=float, default=0.25)
    p.add_argument("--self-test", action="store_true")
    p.add_argument("--output", type=Path)
    a = p.parse_args()
    if a.self_test:
        run_self_tests()
        return 0
    if not a.csv_file:
        p.error("csv_file is required unless --self-test is used")
    cfg = Config(a.battery_kwh, a.initial_soc, a.minimum_soc, a.charge_efficiency,
                 a.discharge_efficiency, a.max_charge_kw, a.max_discharge_kw, a.interval_hours)
    rows = load_rows(a.csv_file)
    groups = defaultdict(list)
    for r in rows:
        groups[r.get("scenario") or "all"].append(r)
    results = {}
    all_steps = []
    for name, group in sorted(groups.items()):
        summary, steps = simulate(group, cfg)
        results[name] = summary
        all_steps.extend(steps)
    output = {"model":"WLL screening simulator 0.1.0", "config":asdict(cfg),
              "warning":"Screening model only. Not an electrical design, safety validation or equipment-sizing approval.",
              "scenarios":results, "steps":all_steps}
    rendered = json.dumps(output, indent=2)
    if a.output:
        a.output.write_text(rendered + "\n", encoding="utf-8")
    print(rendered)
    return 0

if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (ValueError, OSError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        raise SystemExit(2)

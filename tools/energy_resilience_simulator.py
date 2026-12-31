#!/usr/bin/env python3
"""Screening model for critical-load autonomy during grid interruptions."""
from __future__ import annotations
import argparse, csv, json
from dataclasses import dataclass
from pathlib import Path
REQUIRED={"timestamp","total_load_kwh","critical_load_kwh","pv_kwh","grid_available"}
@dataclass
class Config:
    battery_kwh: float
    initial_soc_fraction: float=1.0
    minimum_soc_fraction: float=0.15
    charge_efficiency: float=0.95
    discharge_efficiency: float=0.95
    max_charge_kw: float=5.0
    max_discharge_kw: float=5.0
    interval_hours: float=1.0
    pv_scale: float=1.0
def read_rows(path:Path):
    with path.open(newline="",encoding="utf-8-sig") as f:
        reader=csv.DictReader(f); missing=REQUIRED-set(reader.fieldnames or [])
        if missing: raise ValueError("Missing columns: "+", ".join(sorted(missing)))
        rows=list(reader)
    if not rows: raise ValueError("CSV has no data rows")
    for i,r in enumerate(rows,1):
        total,critical,pv=(float(r[k]) for k in ("total_load_kwh","critical_load_kwh","pv_kwh"))
        if min(total,critical,pv)<0: raise ValueError(f"Row {i}: energy values cannot be negative")
        if critical>total: raise ValueError(f"Row {i}: critical load cannot exceed total load")
        if r["grid_available"] not in ("0","1"): raise ValueError(f"Row {i}: grid_available must be 0 or 1")
    return rows
def simulate(rows,cfg:Config):
    if cfg.battery_kwh<=0 or cfg.interval_hours<=0: raise ValueError("battery and interval must be positive")
    if not 0<=cfg.minimum_soc_fraction<cfg.initial_soc_fraction<=1: raise ValueError("invalid state-of-charge bounds")
    if not 0<cfg.charge_efficiency<=1 or not 0<cfg.discharge_efficiency<=1: raise ValueError("efficiencies must be in (0,1]")
    if min(cfg.max_charge_kw,cfg.max_discharge_kw,cfg.pv_scale)<0: raise ValueError("power limits and PV scale cannot be negative")
    soc=cfg.battery_kwh*cfg.initial_soc_fraction; floor=cfg.battery_kwh*cfg.minimum_soc_fraction
    totals={k:0.0 for k in ("load_kwh","critical_load_kwh","pv_kwh","grid_import_kwh","battery_discharge_kwh","battery_charge_kwh","unmet_critical_kwh","unmet_flexible_kwh","outage_hours")}
    steps=[]; outage_runs=[]; current_run=None
    for r in rows:
        total,critical=float(r["total_load_kwh"]),float(r["critical_load_kwh"]); pv=float(r["pv_kwh"])*cfg.pv_scale; grid=int(r["grid_available"])
        flexible=total-critical
        pv_critical=min(pv,critical); critical_left=critical-pv_critical
        pv_left=pv-pv_critical; pv_flexible=min(pv_left,flexible); flexible_left=flexible-pv_flexible; pv_surplus=max(0.0,pv_left-pv_flexible)
        battery_out=battery_in=unmet_critical=unmet_flexible=grid_import=0.0
        if grid: grid_import=critical_left+flexible_left
        else:
            demand=critical_left+flexible_left
            available=min(max(0.0,soc-floor)*cfg.discharge_efficiency,cfg.max_discharge_kw*cfg.interval_hours)
            battery_out=min(demand,available); soc-=battery_out/cfg.discharge_efficiency
            critical_from_battery=min(critical_left,battery_out); flexible_from_battery=max(0.0,battery_out-critical_from_battery)
            unmet_critical=max(0.0,critical_left-critical_from_battery); unmet_flexible=max(0.0,flexible_left-flexible_from_battery)
            totals["outage_hours"]+=cfg.interval_hours
        battery_in=min(pv_surplus,cfg.max_charge_kw*cfg.interval_hours,max(0.0,cfg.battery_kwh-soc)/cfg.charge_efficiency)
        soc=min(cfg.battery_kwh,soc+battery_in*cfg.charge_efficiency)
        for k,v in (("load_kwh",total),("critical_load_kwh",critical),("pv_kwh",pv),("grid_import_kwh",grid_import),("battery_discharge_kwh",battery_out),("battery_charge_kwh",battery_in),("unmet_critical_kwh",unmet_critical),("unmet_flexible_kwh",unmet_flexible)): totals[k]+=v
        if not grid:
            if current_run is None: current_run={"start":r["timestamp"],"hours":0.0,"critical_service_hours":0.0,"first_critical_failure":None}
            current_run["hours"]+=cfg.interval_hours
            if current_run["first_critical_failure"] is None:
                if unmet_critical<=1e-9: current_run["critical_service_hours"]+=cfg.interval_hours
                else: current_run["first_critical_failure"]=r["timestamp"]
        elif current_run is not None: outage_runs.append(current_run); current_run=None
        steps.append({"timestamp":r["timestamp"],"grid_available":grid,"soc_kwh":round(soc,5),"pv_kwh":round(pv,5),"grid_import_kwh":round(grid_import,5),"battery_discharge_kwh":round(battery_out,5),"battery_charge_kwh":round(battery_in,5),"unmet_critical_kwh":round(unmet_critical,5),"unmet_flexible_kwh":round(unmet_flexible,5)})
    if current_run is not None: outage_runs.append(current_run)
    totals.update({"final_soc_kwh":soc,"minimum_soc_kwh":floor,"critical_service_met":totals["unmet_critical_kwh"]<=1e-9,"outage_events":len(outage_runs),"longest_outage_hours":max((x["hours"] for x in outage_runs),default=0.0),"worst_case_critical_service_hours_before_failure":min((x["critical_service_hours"] if x["first_critical_failure"] else x["hours"] for x in outage_runs),default=0.0)})
    return {"model":"WLL energy resilience screening 0.1.0","warning":"Not electrical design, battery/inverter sizing, protection coordination, fire-safety assessment or guaranteed autonomy. Input intervals must be equal duration.","configuration":cfg.__dict__,"totals":totals,"outage_runs":outage_runs,"steps":steps}
def sensitivity(rows,cfg):
    cases=[]
    for bf in (0.5,1.0,1.5):
        for pf in (0.0,0.5,1.0,1.5):
            c=Config(**{**cfg.__dict__,"battery_kwh":cfg.battery_kwh*bf,"pv_scale":pf}); result=simulate(rows,c)
            cases.append({"battery_factor":bf,"pv_factor":pf,"unmet_critical_kwh":round(result["totals"]["unmet_critical_kwh"],5),"unmet_flexible_kwh":round(result["totals"]["unmet_flexible_kwh"],5),"grid_import_kwh":round(result["totals"]["grid_import_kwh"],5),"final_soc_kwh":round(result["totals"]["final_soc_kwh"],5)})
    return cases
def self_test():
    rows=[{"timestamp":"h1","total_load_kwh":"1.5","critical_load_kwh":"1","pv_kwh":"0","grid_available":"0"},{"timestamp":"h2","total_load_kwh":"1.5","critical_load_kwh":"1","pv_kwh":"0","grid_available":"0"},{"timestamp":"h3","total_load_kwh":"1.5","critical_load_kwh":"1","pv_kwh":"0","grid_available":"1"}]
    x=simulate(rows,Config(3,1,.25,1,1,10,1,1))
    assert x["totals"]["unmet_critical_kwh"]==0 and x["totals"]["unmet_flexible_kwh"]>0
    assert x["totals"]["outage_hours"]==2 and x["outage_runs"][0]["hours"]==2
    short=simulate(rows,Config(1,1,.25,1,1,10,10,1))
    assert short["totals"]["worst_case_critical_service_hours_before_failure"]==0
    pv=simulate([{"timestamp":"p","total_load_kwh":"0.5","critical_load_kwh":"0.3","pv_kwh":"1.0","grid_available":"0"}],Config(2,.5,.1,1,1,10,10,1))
    assert abs(pv["totals"]["battery_charge_kwh"]-.5)<1e-9
    try: simulate(rows,Config(1,1,.2,0.0,.95,0,0,1))
    except ValueError: pass
    else: raise AssertionError("invalid power/efficiency validation failed")
    print("SELF-TEST PASS: critical priority, flexible load shedding, outage duration, SOC reserve, PV charging and parameter validation")
def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("csv_file",nargs="?",type=Path); p.add_argument("--battery-kwh",type=float,default=10); p.add_argument("--initial-soc",type=float,default=1); p.add_argument("--minimum-soc",type=float,default=.15); p.add_argument("--charge-efficiency",type=float,default=.95); p.add_argument("--discharge-efficiency",type=float,default=.95); p.add_argument("--max-charge-kw",type=float,default=5); p.add_argument("--max-discharge-kw",type=float,default=5); p.add_argument("--interval-hours",type=float,default=1); p.add_argument("--pv-scale",type=float,default=1); p.add_argument("--self-test",action="store_true"); p.add_argument("--sensitivity",action="store_true"); p.add_argument("--output",type=Path)
    a=p.parse_args()
    if a.self_test: self_test(); return 0
    if not a.csv_file: p.error("csv_file required unless --self-test")
    rows=read_rows(a.csv_file); cfg=Config(a.battery_kwh,a.initial_soc,a.minimum_soc,a.charge_efficiency,a.discharge_efficiency,a.max_charge_kw,a.max_discharge_kw,a.interval_hours,a.pv_scale)
    result=simulate(rows,cfg)
    if a.sensitivity: result["sensitivity_analysis"]=sensitivity(rows,cfg)
    rendered=json.dumps(result,indent=2)
    if a.output: a.output.write_text(rendered+"\n",encoding="utf-8")
    else: print(rendered)
    return 0
if __name__=="__main__": raise SystemExit(main())

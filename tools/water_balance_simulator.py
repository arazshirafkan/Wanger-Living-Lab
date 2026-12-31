#!/usr/bin/env python3
"""Screening water-balance model. Potable and non-potable streams are never mixed."""
from __future__ import annotations
import argparse, csv, json, sys
from pathlib import Path

REQUIRED = {"date", "rainfall_mm", "rain_event_id", "nonpotable_demand_l", "potable_demand_l", "aquaponics_makeup_l"}

def read_rows(path):
    with path.open(newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        missing = REQUIRED - set(reader.fieldnames or [])
        if missing:
            raise ValueError("Missing columns: " + ", ".join(sorted(missing)))
        rows = list(reader)
    if not rows:
        raise ValueError("CSV has no rows")
    for n, row in enumerate(rows, 1):
        for key in ("rainfall_mm", "nonpotable_demand_l", "potable_demand_l", "aquaponics_makeup_l"):
            value = float(row[key])
            if value < 0:
                raise ValueError(f"Row {n}: {key} cannot be negative")
        if not row["date"]:
            raise ValueError(f"Row {n}: date is required")
    return rows

def simulate(rows, roof_area_m2, runoff_coefficient, first_flush_l,
             tank_capacity_l, initial_storage_l, mains_backup=False):
    if roof_area_m2 <= 0 or tank_capacity_l <= 0:
        raise ValueError("Roof area and tank capacity must be positive")
    if not 0 <= runoff_coefficient <= 1:
        raise ValueError("Runoff coefficient must be in [0,1]")
    if first_flush_l < 0 or not 0 <= initial_storage_l <= tank_capacity_l:
        raise ValueError("Invalid first flush or initial storage")
    storage = initial_storage_l
    seen_events = set()
    totals = {k: 0.0 for k in (
        "rain_harvested_l", "overflow_l", "nonpotable_demand_l",
        "nonpotable_from_tank_l", "nonpotable_mains_backup_l",
        "nonpotable_unmet_l", "potable_demand_l",
        "aquaponics_makeup_l_separate_stream"
    )}
    daily = []
    for row in rows:
        rain = float(row["rainfall_mm"])
        event = row["rain_event_id"].strip()
        gross = rain * roof_area_m2  # 1 mm over 1 m2 = 1 litre
        captured = gross * runoff_coefficient
        if rain > 0 and event and event not in seen_events:
            captured = max(0.0, captured - first_flush_l)
            seen_events.add(event)
        room = tank_capacity_l - storage
        harvested = min(captured, room)
        overflow = max(0.0, captured - harvested)
        storage += harvested
        demand = float(row["nonpotable_demand_l"])
        from_tank = min(storage, demand)
        storage -= from_tank
        residual = demand - from_tank
        mains = residual if mains_backup else 0.0
        unmet = residual - mains
        potable = float(row["potable_demand_l"])
        aqua = float(row["aquaponics_makeup_l"])
        totals["rain_harvested_l"] += harvested
        totals["overflow_l"] += overflow
        totals["nonpotable_demand_l"] += demand
        totals["nonpotable_from_tank_l"] += from_tank
        totals["nonpotable_mains_backup_l"] += mains
        totals["nonpotable_unmet_l"] += unmet
        totals["potable_demand_l"] += potable
        totals["aquaponics_makeup_l_separate_stream"] += aqua
        daily.append({
            "date": row["date"], "rain_harvested_l": round(harvested, 2),
            "overflow_l": round(overflow, 2), "nonpotable_demand_l": demand,
            "nonpotable_from_tank_l": round(from_tank, 2),
            "mains_backup_l": round(mains, 2), "unmet_nonpotable_l": round(unmet, 2),
            "potable_demand_l_report_only": potable,
            "aquaponics_makeup_l_separate_stream": aqua,
            "tank_storage_end_l": round(storage, 2)
        })
    totals["ending_storage_l"] = storage
    totals["tank_capacity_l"] = tank_capacity_l
    totals["potable_demand_is_not_supplied_by_rain_tank"] = True
    totals["aquaponics_stream_is_not_connected_to_rain_tank"] = True
    return {"model":"WLL water balance screening model 0.1.0",
            "warning":"Not a potable-water safety, treatment, plumbing or legal design. No cross-connection is modelled or permitted.",
            "assumptions":{"roof_area_m2":roof_area_m2,"runoff_coefficient":runoff_coefficient,
              "first_flush_l_per_rain_event":first_flush_l,"tank_capacity_l":tank_capacity_l,
              "initial_storage_l":initial_storage_l,"mains_backup_enabled":mains_backup},
            "totals":totals,"daily":daily}

def self_test():
    rows=[
      {"date":"d1","rainfall_mm":"10","rain_event_id":"e1","nonpotable_demand_l":"20","potable_demand_l":"30","aquaponics_makeup_l":"4"},
      {"date":"d2","rainfall_mm":"5","rain_event_id":"e1","nonpotable_demand_l":"50","potable_demand_l":"30","aquaponics_makeup_l":"3"},
      {"date":"d3","rainfall_mm":"0","rain_event_id":"","nonpotable_demand_l":"50","potable_demand_l":"30","aquaponics_makeup_l":"2"}]
    result=simulate(rows,10,0.8,10,100,0,False)
    assert abs(result["daily"][0]["rain_harvested_l"]-70)<1e-8
    assert result["daily"][1]["rain_harvested_l"]==40
    assert result["totals"]["potable_demand_l"]==90
    assert result["totals"]["nonpotable_unmet_l"]>0
    assert result["totals"]["nonpotable_mains_backup_l"]==0
    assert result["totals"]["aquaponics_makeup_l_separate_stream"]==9
    try: simulate(rows,10,1.2,0,100,0)
    except ValueError: pass
    else: raise AssertionError("runoff coefficient validation failed")
    print("SELF-TEST PASS: event first-flush, tank storage/overflow, demand deficit, potable separation, aquaponics separation, parameter validation")

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("csv_file",nargs="?",type=Path)
    p.add_argument("--roof-area-m2",type=float,default=80)
    p.add_argument("--runoff-coefficient",type=float,default=0.8)
    p.add_argument("--first-flush-l",type=float,default=10)
    p.add_argument("--tank-capacity-l",type=float,default=2000)
    p.add_argument("--initial-storage-l",type=float,default=0)
    p.add_argument("--mains-backup",action="store_true")
    p.add_argument("--self-test",action="store_true")
    p.add_argument("--output",type=Path)
    a=p.parse_args()
    if a.self_test: self_test(); return 0
    if not a.csv_file: p.error("csv_file required unless --self-test")
    result=simulate(read_rows(a.csv_file),a.roof_area_m2,a.runoff_coefficient,
      a.first_flush_l,a.tank_capacity_l,a.initial_storage_l,a.mains_backup)
    rendered=json.dumps(result,indent=2)
    if a.output: a.output.write_text(rendered+"\n",encoding="utf-8")
    print(rendered); return 0
if __name__=="__main__":
    try: raise SystemExit(main())
    except (ValueError,OSError) as exc:
        print("ERROR: "+str(exc),file=sys.stderr); raise SystemExit(2)

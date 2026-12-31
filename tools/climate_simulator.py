#!/usr/bin/env python3
"""Screening single-zone temperature and moisture model; not HVAC design."""
from __future__ import annotations
import argparse,csv,json,math,sys
from pathlib import Path
REQUIRED={"timestamp","zone","outdoor_temp_c","outdoor_rh_pct","solar_gain_kwh","internal_gain_kwh","moisture_generation_kg_h"}
def saturation_vapor_pressure_kpa(t):
    return 0.61094*math.exp((17.625*t)/(t+243.04))
def humidity_ratio_from_rh(t,rh,pressure_kpa=101.325):
    vapor=(rh/100.0)*saturation_vapor_pressure_kpa(t)
    return 0.62198*vapor/(pressure_kpa-vapor)
def rh_from_humidity_ratio(t,w,pressure_kpa=101.325):
    vapor=pressure_kpa*w/(0.62198+w)
    return max(0.0,min(100.0,100.0*vapor/saturation_vapor_pressure_kpa(t)))
def dew_point_c(t,rh):
    if rh<=0: return -100.0
    a=17.625;b=243.04
    g=math.log(rh/100.0)+(a*t)/(b+t)
    return b*g/(a-g)
def read_rows(path):
    with path.open(newline="",encoding="utf-8-sig") as f:
        reader=csv.DictReader(f); missing=REQUIRED-set(reader.fieldnames or [])
        if missing: raise ValueError("Missing columns: "+", ".join(sorted(missing)))
        rows=list(reader)
    if not rows: raise ValueError("CSV has no rows")
    for i,r in enumerate(rows,1):
        for k in ("outdoor_rh_pct",):
            if not 0<=float(r[k])<=100: raise ValueError(f"Row {i}: {k} must be 0..100")
        for k in ("solar_gain_kwh","internal_gain_kwh","moisture_generation_kg_h"):
            if float(r[k])<0: raise ValueError(f"Row {i}: {k} cannot be negative")
    return rows
def simulate(rows,cfg):
    volume=cfg["volume_m3"]; mass=cfg["thermal_mass_kwh_per_k"]
    if min(volume,mass,cfg["interval_hours"])<=0: raise ValueError("volume, thermal mass and interval must be positive")
    indoor=cfg["initial_indoor_temp_c"]
    w=humidity_ratio_from_rh(indoor,cfg["initial_indoor_rh_pct"])
    rho=1.2; cp=0.001005
    totals={"heating_electricity_kwh":0.0,"cooling_electricity_kwh":0.0,"dehumidification_kg":0.0,
      "hours_below_setpoint":0.0,"hours_above_setpoint":0.0,"hours_rh_above_limit":0.0,
      "hours_condensation_risk":0.0}
    steps=[]
    for r in rows:
        dt=cfg["interval_hours"]; out=float(r["outdoor_temp_c"]); orh=float(r["outdoor_rh_pct"])
        solar=float(r["solar_gain_kwh"])*cfg["solar_gain_factor"]
        internal=float(r["internal_gain_kwh"])
        # Envelope heat transfer plus ventilation sensible load.
        ventilation_m3_h=cfg["ventilation_ach"]*volume
        ua_kw_k=cfg["envelope_ua_w_k"]/1000.0 + ventilation_m3_h*rho*cp
        free_delta=(ua_kw_k*(out-indoor)*dt + solar + internal)/mass
        trial=indoor+free_delta
        heat=0.0; cool=0.0
        if trial<cfg["heating_setpoint_c"]:
            required=(cfg["heating_setpoint_c"]-trial)*mass
            heat=min(required,cfg["heating_capacity_kw"]*dt)
            trial+=heat/mass
        elif trial>cfg["cooling_setpoint_c"]:
            required=(trial-cfg["cooling_setpoint_c"])*mass
            cool=min(required,cfg["cooling_capacity_kw"]*dt)
            trial-=cool/mass
        indoor=trial
        # Moisture ratio mixing with outdoor air plus internal moisture and dehumidification.
        wo=humidity_ratio_from_rh(out,orh)
        dry_air_kg=rho*volume
        exchange_fraction=min(1.0,1-math.exp(-cfg["ventilation_ach"]*dt))
        w += (wo-w)*exchange_fraction
        w += float(r["moisture_generation_kg_h"])*dt/max(dry_air_kg,1e-9)
        rh=rh_from_humidity_ratio(indoor,w)
        dehum=0.0
        if rh>cfg["rh_upper_limit_pct"]:
            target=humidity_ratio_from_rh(indoor,cfg["rh_upper_limit_pct"])
            dehum=min(max(0.0,(w-target)*dry_air_kg),cfg["dehumidification_capacity_kg_h"]*dt)
            w-=dehum/max(dry_air_kg,1e-9)
            rh=rh_from_humidity_ratio(indoor,w)
        dew=dew_point_c(indoor,rh)
        surface=indoor-cfg["surface_temp_margin_c"]
        totals["heating_electricity_kwh"]+=heat/cfg["heating_cop"]
        totals["cooling_electricity_kwh"]+=cool/cfg["cooling_cop"]
        totals["dehumidification_kg"]+=dehum
        totals["hours_below_setpoint"]+=dt if indoor<cfg["heating_setpoint_c"] else 0
        totals["hours_above_setpoint"]+=dt if indoor>cfg["cooling_setpoint_c"] else 0
        totals["hours_rh_above_limit"]+=dt if rh>cfg["rh_upper_limit_pct"] else 0
        totals["hours_condensation_risk"]+=dt if dew>=surface else 0
        steps.append({"timestamp":r["timestamp"],"zone":r["zone"],"indoor_temp_c":round(indoor,2),
          "indoor_rh_pct":round(rh,1),"dew_point_c":round(dew,2),"estimated_surface_temp_c":round(surface,2),
          "heating_thermal_kwh":round(heat,3),"cooling_thermal_kwh":round(cool,3),
          "dehumidification_kg":round(dehum,3),"condensation_risk":dew>=surface})
    totals["estimated_hvac_electricity_kwh"]=totals["heating_electricity_kwh"]+totals["cooling_electricity_kwh"]
    return {"model":"WLL single-zone climate screening model 0.1.0",
      "warning":"Simplified single-zone model. Not a building-physics, ventilation-compliance, mold, comfort or HVAC sizing design.",
      "configuration":cfg,"totals":totals,"steps":steps}
def self_test():
    assert abs(rh_from_humidity_ratio(20,humidity_ratio_from_rh(20,50))-50)<1e-6
    rows=[{"timestamp":"1","zone":"house","outdoor_temp_c":"0","outdoor_rh_pct":"80","solar_gain_kwh":"0","internal_gain_kwh":"0","moisture_generation_kg_h":"0"},
          {"timestamp":"2","zone":"house","outdoor_temp_c":"0","outdoor_rh_pct":"80","solar_gain_kwh":"0","internal_gain_kwh":"0","moisture_generation_kg_h":"0"}]
    cfg={"volume_m3":100,"thermal_mass_kwh_per_k":5,"interval_hours":1,"initial_indoor_temp_c":10,
      "initial_indoor_rh_pct":50,"envelope_ua_w_k":100,"ventilation_ach":0.5,"solar_gain_factor":1,
      "heating_setpoint_c":20,"cooling_setpoint_c":26,"heating_capacity_kw":5,"cooling_capacity_kw":5,
      "heating_cop":3,"cooling_cop":3,"rh_upper_limit_pct":65,"dehumidification_capacity_kg_h":1,"surface_temp_margin_c":2}
    result=simulate(rows,cfg)
    assert result["steps"][0]["indoor_temp_c"]>10
    assert result["totals"]["heating_electricity_kwh"]>0
    assert 0<=result["steps"][0]["indoor_rh_pct"]<=100
    print("SELF-TEST PASS: psychrometric round-trip, heating response, humidity bounds and energy accounting")
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("csv_file",nargs="?",type=Path)
    p.add_argument("--self-test",action="store_true");p.add_argument("--output",type=Path);p.add_argument("--zone",default=None,help="select one zone, e.g. house or greenhouse")
    p.add_argument("--interval-hours",type=float,default=1);p.add_argument("--volume-m3",type=float,default=250)
    p.add_argument("--thermal-mass-kwh-per-k",type=float,default=12);p.add_argument("--initial-indoor-temp-c",type=float,default=20)
    p.add_argument("--initial-indoor-rh-pct",type=float,default=50);p.add_argument("--envelope-ua-w-k",type=float,default=180)
    p.add_argument("--ventilation-ach",type=float,default=0.5);p.add_argument("--solar-gain-factor",type=float,default=1)
    p.add_argument("--heating-setpoint-c",type=float,default=20);p.add_argument("--cooling-setpoint-c",type=float,default=26)
    p.add_argument("--heating-capacity-kw",type=float,default=6);p.add_argument("--cooling-capacity-kw",type=float,default=6)
    p.add_argument("--heating-cop",type=float,default=3);p.add_argument("--cooling-cop",type=float,default=3)
    p.add_argument("--rh-upper-limit-pct",type=float,default=65);p.add_argument("--dehumidification-capacity-kg-h",type=float,default=1)
    p.add_argument("--surface-temp-margin-c",type=float,default=2)
    a=p.parse_args()
    if a.self_test:self_test();return 0
    if not a.csv_file:p.error("csv_file required unless --self-test")
    cfg={k:getattr(a,k) for k in ("interval_hours","volume_m3","thermal_mass_kwh_per_k","initial_indoor_temp_c","initial_indoor_rh_pct","envelope_ua_w_k","ventilation_ach","solar_gain_factor","heating_setpoint_c","cooling_setpoint_c","heating_capacity_kw","cooling_capacity_kw","heating_cop","cooling_cop","rh_upper_limit_pct","dehumidification_capacity_kg_h","surface_temp_margin_c")}
    if cfg["heating_cop"]<=0 or cfg["cooling_cop"]<=0 or not 0<=cfg["initial_indoor_rh_pct"]<=100 or not 0<cfg["rh_upper_limit_pct"]<=100: raise ValueError("Invalid COP or RH settings")
    if min(cfg["envelope_ua_w_k"],cfg["ventilation_ach"],cfg["heating_capacity_kw"],cfg["cooling_capacity_kw"],cfg["dehumidification_capacity_kg_h"],cfg["surface_temp_margin_c"],cfg["solar_gain_factor"])<0: raise ValueError("UA, ventilation, capacities, surface margin and solar factor cannot be negative")
    rows=read_rows(a.csv_file)
    if a.zone: rows=[r for r in rows if r["zone"]==a.zone]
    if not rows: raise ValueError("No input rows for selected zone")
    result=simulate(rows,cfg);result["selected_zone"]=a.zone or "all (same configuration applied to every row)";rendered=json.dumps(result,indent=2)
    if a.output:a.output.write_text(rendered+"\n",encoding="utf-8")
    print(rendered);return 0
if __name__=="__main__":
    try:raise SystemExit(main())
    except (ValueError,OSError) as exc:print("ERROR: "+str(exc),file=sys.stderr);raise SystemExit(2)

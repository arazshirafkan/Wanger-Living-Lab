#!/usr/bin/env python3
"""Lifecycle cost screening with explicit evidence provenance and no silent blanks."""
from __future__ import annotations
import argparse,csv,json,math
from pathlib import Path
FIELDS={"asset_id","category","currency","quantity","capex_per_unit","installation_per_unit","annual_energy_per_unit","annual_consumables_per_unit","annual_service_per_unit","annual_paid_labor_hours","paid_labor_rate","annual_household_labor_hours","household_labor_rate","replacement_interval_years","replacement_cost_per_unit","disposal_cost_per_unit","annual_insurance_per_unit","evidence_status","evidence_reference"}
NUMERIC={"quantity","capex_per_unit","installation_per_unit","annual_energy_per_unit","annual_consumables_per_unit","annual_service_per_unit","annual_paid_labor_hours","paid_labor_rate","annual_household_labor_hours","household_labor_rate","replacement_interval_years","replacement_cost_per_unit","disposal_cost_per_unit","annual_insurance_per_unit"}
def load_assets(path):
    with path.open(newline="",encoding="utf-8-sig") as f:
        reader=csv.DictReader(f); missing=FIELDS-set(reader.fieldnames or [])
        if missing: raise ValueError("Missing columns: "+", ".join(sorted(missing)))
        rows=list(reader)
    if not rows: raise ValueError("No asset rows")
    seen=set(); assets=[]
    for i,r in enumerate(rows,1):
        if not r["asset_id"] or r["asset_id"] in seen: raise ValueError(f"Row {i}: asset_id must be unique")
        if len(r["currency"].strip())!=3 or not r["currency"].strip().isalpha(): raise ValueError(f"Row {i}: currency must be a 3-letter code")
        seen.add(r["asset_id"])
        for k in FIELDS:
            if not r[k].strip(): raise ValueError(f"Row {i}: {k} is blank; unknown is not zero")
        if r["evidence_status"] not in {"measured","quoted","manufacturer","assumption","synthetic"}: raise ValueError(f"Row {i}: invalid evidence_status")
        if r["evidence_status"] in {"measured","quoted","manufacturer"} and r["evidence_reference"].lower() in {"none","n/a","synthetic","placeholder"}: raise ValueError(f"Row {i}: evidence reference required for {r['evidence_status']}")
        x={**r}
        for k in NUMERIC:
            x[k]=float(r[k])
            if not math.isfinite(x[k]) or x[k]<0: raise ValueError(f"Row {i}: {k} must be finite and non-negative")
        if x["quantity"]<=0: raise ValueError(f"Row {i}: quantity must be greater than zero")
        if x["replacement_interval_years"]<=0 or not x["replacement_interval_years"].is_integer(): raise ValueError(f"Row {i}: replacement_interval_years must be a positive whole number")
        assets.append(x)
    currencies={x["currency"].upper() for x in assets}
    if len(currencies)!=1: raise ValueError("All assets in one run must use the same currency")
    return assets,currencies.pop()
def model(assets,horizon_years=20,discount_rate=0.04,annual_inflation=0.02,scenario_multipliers=None):
    if horizon_years<1 or horizon_years>60: raise ValueError("horizon_years must be 1..60")
    if not 0<=discount_rate<1 or not 0<=annual_inflation<1: raise ValueError("discount and inflation rates must be in [0,1)")
    m=scenario_multipliers or {"energy":1.0,"service":1.0,"replacement":1.0}
    cashflows=[{"year":0,"capex_and_installation":0.0,"recurring_cash_opex":0.0,"household_labor_economic_cost":0.0,"replacement_and_disposal":0.0,"total_cash_flow":0.0,"total_economic_cost":0.0}]
    asset_results=[]
    for a in assets:
        q=a["quantity"]; capex=q*(a["capex_per_unit"]+a["installation_per_unit"])
        annual_cash=q*(a["annual_energy_per_unit"]*m["energy"]+a["annual_consumables_per_unit"]+a["annual_service_per_unit"]*m["service"]+a["annual_paid_labor_hours"]*a["paid_labor_rate"]+a["annual_insurance_per_unit"])
        annual_household=q*a["annual_household_labor_hours"]*a["household_labor_rate"]
        replacement=q*a["replacement_cost_per_unit"]*m["replacement"]
        disposal=q*a["disposal_cost_per_unit"]
        cashflows[0]["capex_and_installation"]+=capex;cashflows[0]["total_cash_flow"]+=capex;cashflows[0]["total_economic_cost"]+=capex
        replacement_events=[]
        for year in range(1,horizon_years+1):
            row=cashflows[year] if len(cashflows)>year else None
            if row is None:
                row={"year":year,"capex_and_installation":0.0,"recurring_cash_opex":0.0,"household_labor_economic_cost":0.0,"replacement_and_disposal":0.0,"total_cash_flow":0.0,"total_economic_cost":0.0}
                cashflows.append(row)
            inflation=(1+annual_inflation)**(year-1)
            recurring=annual_cash*inflation; household=annual_household*inflation
            row["recurring_cash_opex"]+=recurring;row["household_labor_economic_cost"]+=household;row["total_cash_flow"]+=recurring;row["total_economic_cost"]+=recurring+household
            if year % int(round(a["replacement_interval_years"]))==0:
                rep=replacement*((1+annual_inflation)**year); disp=disposal*((1+annual_inflation)**year)
                row["replacement_and_disposal"]+=rep+disp;row["total_cash_flow"]+=rep+disp;row["total_economic_cost"]+=rep+disp
                replacement_events.append({"year":year,"replacement_cost":round(rep,2),"disposal_cost":round(disp,2)})
        asset_results.append({"asset_id":a["asset_id"],"category":a["category"],"evidence_status":a["evidence_status"],"evidence_reference":a["evidence_reference"],"initial_capex_and_installation":round(capex,2),"annual_cash_opex_year_1":round(annual_cash,2),"annual_household_labor_economic_cost_year_1":round(annual_household,2),"annualized_replacement_reserve_year_1":round(replacement/a["replacement_interval_years"],2),"replacement_events":replacement_events})
    for row in cashflows:
        row["discount_factor"]=round(1/((1+discount_rate)**row["year"]),8)
        row["discounted_cash_cost"]=round(row["total_cash_flow"]*row["discount_factor"],2)
        row["discounted_economic_cost"]=round(row["total_economic_cost"]*row["discount_factor"],2)
        for k in ("capex_and_installation","recurring_cash_opex","household_labor_economic_cost","replacement_and_disposal","total_cash_flow","total_economic_cost"): row[k]=round(row[k],2)
    return {"model":"WLL lifecycle cost screening 0.1.0","currency":assets[0]["currency"].upper(),"horizon_years":horizon_years,"discount_rate":discount_rate,"annual_inflation":annual_inflation,"scenario_multipliers":m,"assets":asset_results,"annual_cashflows":cashflows,"totals":{"initial_capex_and_installation":cashflows[0]["capex_and_installation"],"nominal_cash_cost":round(sum(x["total_cash_flow"] for x in cashflows),2),"nominal_economic_cost_including_household_labor":round(sum(x["total_economic_cost"] for x in cashflows),2),"npv_cash_cost":round(sum(x["discounted_cash_cost"] for x in cashflows),2),"npv_economic_cost_including_household_labor":round(sum(x["discounted_economic_cost"] for x in cashflows),2),"year_1_annual_cash_opex":round(cashflows[1]["recurring_cash_opex"],2),"year_1_household_labor_economic_cost":round(cashflows[1]["household_labor_economic_cost"],2)},"evidence_summary":{"asset_count":len(assets),"statuses":{s:sum(1 for a in assets if a["evidence_status"]==s) for s in ("measured","quoted","manufacturer","assumption","synthetic")},"all_values_are_site_verified":all(a["evidence_status"] in {"measured","quoted","manufacturer"} for a in assets)},"warning":"Screening estimate only. Values must be supported by sources. Household labor is shown separately as economic cost, not cash expense. Excludes tax, financing, salvage, insurance gaps, tariff structures, replacement downtime, emergency premiums, uncertainty distributions and project-specific regulatory obligations. Do not treat assumptions or synthetic values as a budget or quote."}
def sensitivity(assets,horizon,discount,inflation):
    cases=[]
    for energy in (0.8,1.0,1.3):
        for service in (0.8,1.0,1.5):
            for replacement in (0.8,1.0,1.5):
                x=model(assets,horizon,discount,inflation,{"energy":energy,"service":service,"replacement":replacement})
                cases.append({"energy_multiplier":energy,"service_multiplier":service,"replacement_multiplier":replacement,"npv_cash_cost":x["totals"]["npv_cash_cost"],"npv_economic_cost":x["totals"]["npv_economic_cost_including_household_labor"]})
    return cases
def self_test():
    a={"asset_id":"TEST","category":"pump","currency":"EUR","quantity":1,"capex_per_unit":1000,"installation_per_unit":100,"annual_energy_per_unit":100,"annual_consumables_per_unit":20,"annual_service_per_unit":30,"annual_paid_labor_hours":2,"paid_labor_rate":25,"annual_household_labor_hours":5,"household_labor_rate":20,"replacement_interval_years":5,"replacement_cost_per_unit":500,"disposal_cost_per_unit":10,"annual_insurance_per_unit":0,"evidence_status":"synthetic","evidence_reference":"test-fixture"}
    x=model([a],5,0,0)
    assert x["totals"]["initial_capex_and_installation"]==1100
    assert x["totals"]["year_1_annual_cash_opex"]==200
    assert x["totals"]["year_1_household_labor_economic_cost"]==100
    assert x["annual_cashflows"][5]["replacement_and_disposal"]==510
    assert x["totals"]["nominal_cash_cost"]==2610
    print("SELF-TEST PASS: explicit inputs, cash/economic cost separation, inflation/discount cashflows and replacement events")
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("assets_csv",nargs="?",type=Path);p.add_argument("--horizon-years",type=int,default=20);p.add_argument("--discount-rate",type=float,default=.04);p.add_argument("--inflation-rate",type=float,default=.02);p.add_argument("--sensitivity",action="store_true");p.add_argument("--self-test",action="store_true");p.add_argument("--output",type=Path);a=p.parse_args()
    if a.self_test:self_test();return 0
    if not a.assets_csv:p.error("assets_csv required unless --self-test")
    assets,currency=load_assets(a.assets_csv);result=model(assets,a.horizon_years,a.discount_rate,a.inflation_rate)
    if a.sensitivity:result["sensitivity_analysis"]=sensitivity(assets,a.horizon_years,a.discount_rate,a.inflation_rate)
    rendered=json.dumps(result,indent=2)
    if a.output:a.output.write_text(rendered+"\n",encoding="utf-8")
    else:print(rendered)
    return 0
if __name__=="__main__":raise SystemExit(main())

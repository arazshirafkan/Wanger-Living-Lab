#!/usr/bin/env python3
"""Privacy-safe weekly care and maintenance coverage screening model."""
from __future__ import annotations
import argparse,csv,json
from pathlib import Path
REQUIRED={"task_id","domain","required_hours_week","primary_role","primary_capacity_hours_week","backup_role","backup_capacity_hours_week","external_hours_week","external_cost_per_hour","criticality","guardian_required"}
SCENARIOS={"parent_a_absent":{"parent_b","trusted_guardian","care_provider","maintenance_contractor"},"parent_b_absent":{"parent_a","trusted_guardian","care_provider","maintenance_contractor"},"both_parents_absent":{"trusted_guardian","care_provider","maintenance_contractor"}}
def read_tasks(path):
    with path.open(newline="",encoding="utf-8-sig") as f:
        reader=csv.DictReader(f); missing=REQUIRED-set(reader.fieldnames or [])
        if missing: raise ValueError("Missing columns: "+", ".join(sorted(missing)))
        rows=list(reader)
    if not rows: raise ValueError("No task rows")
    ids=set()
    for i,r in enumerate(rows,1):
        if not r["task_id"] or r["task_id"] in ids: raise ValueError(f"Row {i}: task_id must be unique and non-empty")
        ids.add(r["task_id"])
        for k in ("required_hours_week","primary_capacity_hours_week","backup_capacity_hours_week","external_hours_week","external_cost_per_hour"):
            if float(r[k])<0: raise ValueError(f"Row {i}: {k} cannot be negative")
        if r["criticality"] not in {"critical","high","normal"}: raise ValueError(f"Row {i}: invalid criticality")
        if r["guardian_required"] not in {"0","1"}: raise ValueError(f"Row {i}: guardian_required must be 0 or 1")
    return rows
def evaluate(rows,scenario,roles):
    result={"scenario":scenario,"roles_available":sorted(roles),"required_hours_week":0.0,"covered_by_household_or_guardian_hours":0.0,"outsourced_hours_week":0.0,"uncovered_hours_week":0.0,"estimated_external_cost_week":0.0,"critical_uncovered_hours_week":0.0,"guardian_coverage_gaps":[],"tasks":[]}
    for r in rows:
        req=float(r["required_hours_week"]); result["required_hours_week"]+=req
        primary=r["primary_role"] in roles; backup=r["backup_role"] in roles
        guardian_ok=(r["guardian_required"]!="1" or bool(roles & {"trusted_guardian","parent_a","parent_b"}))
        available=min(req,(float(r["primary_capacity_hours_week"]) if primary else 0.0)+(float(r["backup_capacity_hours_week"]) if backup else 0.0))
        remaining=req-available; external=min(remaining,float(r["external_hours_week"])) if guardian_ok else 0.0
        uncovered=max(0.0,remaining-external); cost=external*float(r["external_cost_per_hour"])
        result["covered_by_household_or_guardian_hours"]+=available; result["outsourced_hours_week"]+=external; result["uncovered_hours_week"]+=uncovered; result["estimated_external_cost_week"]+=cost
        if r["criticality"]=="critical": result["critical_uncovered_hours_week"]+=uncovered
        if r["guardian_required"]=="1" and not guardian_ok: result["guardian_coverage_gaps"].append(r["task_id"])
        result["tasks"].append({"task_id":r["task_id"],"domain":r["domain"],"required_hours_week":req,"covered_hours_week":available,"outsourced_hours_week":external,"uncovered_hours_week":uncovered,"criticality":r["criticality"],"guardian_required":r["guardian_required"]=="1","estimated_external_cost_week":cost})
    result["estimated_external_cost_26_week_proxy"]=result["estimated_external_cost_week"]*26
    result["coverage_complete"]=result["uncovered_hours_week"]<=1e-9 and not result["guardian_coverage_gaps"]
    result["warning"]="Role labels are abstract placeholders, not named people, confirmed availability, legal guardianship or service contracts. Outsourcing never substitutes for a responsible legal guardian where one is required. Weekly hours do not prove 24/7 coverage."
    return result
def self_test():
    rows=[{"task_id":"CHILD","domain":"child_supervision","required_hours_week":"20","primary_role":"parent_a","primary_capacity_hours_week":"20","backup_role":"trusted_guardian","backup_capacity_hours_week":"20","external_hours_week":"0","external_cost_per_hour":"0","criticality":"critical","guardian_required":"1"},{"task_id":"MAINT","domain":"routine_maintenance","required_hours_week":"5","primary_role":"parent_a","primary_capacity_hours_week":"5","backup_role":"maintenance_contractor","backup_capacity_hours_week":"0","external_hours_week":"5","external_cost_per_hour":"20","criticality":"high","guardian_required":"0"}]
    x=evaluate(rows,"both_parents_absent",SCENARIOS["both_parents_absent"])
    assert x["coverage_complete"] and x["outsourced_hours_week"]==5
    y=evaluate(rows,"no_guardian",{"maintenance_contractor"})
    assert y["guardian_coverage_gaps"]==["CHILD"] and y["critical_uncovered_hours_week"]==20 and y["uncovered_hours_week"]==20
    print("SELF-TEST PASS: parent-absence scenarios, guardian-required task protection, outsourcing limits, uncovered critical hours and cost calculation")
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("csv_file",nargs="?",type=Path);p.add_argument("--self-test",action="store_true");p.add_argument("--output",type=Path);a=p.parse_args()
    if a.self_test:self_test();return 0
    if not a.csv_file:p.error("csv_file required unless --self-test")
    rows=read_tasks(a.csv_file);result={"model":"WLL care and maintenance coverage screening 0.1.0","scenarios":[evaluate(rows,k,v) for k,v in SCENARIOS.items()]}
    rendered=json.dumps(result,indent=2)
    if a.output:a.output.write_text(rendered+"\n",encoding="utf-8")
    else:print(rendered)
    return 0
if __name__=="__main__":raise SystemExit(main())

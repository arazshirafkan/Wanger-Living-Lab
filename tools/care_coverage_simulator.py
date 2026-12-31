#!/usr/bin/env python3
"""Privacy-safe weekly care and maintenance coverage screening model."""
from __future__ import annotations
import argparse,csv,json
from pathlib import Path
SCENARIOS={"parent_a_absent","parent_b_absent","both_parents_absent"}
GUARDIAN_ROLES={"parent_a","parent_b","trusted_guardian"}
SERVICE_ROLES={"care_provider","maintenance_contractor","qualified_technician"}
TASK_COLUMNS={"task_id","domain","required_hours_week","primary_role","backup_role","backup_hourly_cost","criticality","guardian_required"}
def read_tasks(path):
    with path.open(newline="",encoding="utf-8-sig") as f:
        reader=csv.DictReader(f); missing=TASK_COLUMNS-set(reader.fieldnames or [])
        if missing: raise ValueError("Missing task columns: "+", ".join(sorted(missing)))
        rows=list(reader)
    if not rows: raise ValueError("No task rows")
    ids=set()
    for i,r in enumerate(rows,1):
        if not r["task_id"] or r["task_id"] in ids: raise ValueError(f"Row {i}: task_id must be unique and non-empty")
        ids.add(r["task_id"])
        if float(r["required_hours_week"])<0 or float(r["backup_hourly_cost"])<0: raise ValueError(f"Row {i}: hours and cost cannot be negative")
        if r["criticality"] not in {"critical","high","normal"}: raise ValueError(f"Row {i}: invalid criticality")
        if r["guardian_required"] not in {"0","1"}: raise ValueError(f"Row {i}: guardian_required must be 0 or 1")
    return rows
def read_capacities(path):
    with path.open(newline="",encoding="utf-8-sig") as f:
        reader=csv.DictReader(f); required={"scenario","role","available_hours_week"}; missing=required-set(reader.fieldnames or [])
        if missing: raise ValueError("Missing capacity columns: "+", ".join(sorted(missing)))
        rows=list(reader)
    caps={s:{} for s in SCENARIOS}
    for i,r in enumerate(rows,1):
        scenario,role=r["scenario"],r["role"]
        if scenario not in SCENARIOS: raise ValueError(f"Row {i}: unknown scenario {scenario}")
        if not role: raise ValueError(f"Row {i}: role is required")
        if role in caps[scenario]: raise ValueError(f"Row {i}: duplicate role capacity for {scenario}/{role}")
        value=float(r["available_hours_week"])
        if value<0: raise ValueError(f"Row {i}: available hours cannot be negative")
        caps[scenario][role]=value
    if not rows or any(not caps[s] for s in SCENARIOS): raise ValueError("Capacity CSV must define at least one role for each absence scenario")
    return caps
def evaluate(tasks,scenario,capacities):
    remaining=dict(capacities); result={"scenario":scenario,"role_capacity_initial_hours_week":dict(capacities),"role_capacity_remaining_hours_week":{},"required_hours_week":0.0,"covered_by_parent_or_guardian_hours":0.0,"covered_by_service_hours":0.0,"uncovered_hours_week":0.0,"estimated_external_cost_week":0.0,"estimated_external_cost_26_week_proxy":0.0,"critical_uncovered_hours_week":0.0,"guardian_coverage_gaps":[],"tasks":[]}
    priority={"critical":0,"high":1,"normal":2}; ordered=sorted(tasks,key=lambda x:(priority[x["criticality"]],x["task_id"]))
    for r in ordered:
        req=float(r["required_hours_week"]); result["required_hours_week"]+=req
        guardian=r["guardian_required"]=="1"; primary=r["primary_role"].strip(); backup=r["backup_role"].strip()
        covered=0.0; household=0.0; service=0.0
        for role in (primary,backup):
            if not role or role=="-" or covered>=req: continue
            if guardian and role not in GUARDIAN_ROLES: continue
            take=min(req-covered,remaining.get(role,0.0)); remaining[role]=remaining.get(role,0.0)-take; covered+=take
            if role in SERVICE_ROLES: service+=take
            else: household+=take
        uncovered=max(0.0,req-covered); cost=service*float(r["backup_hourly_cost"])
        if guardian and uncovered>1e-9: result["guardian_coverage_gaps"].append(r["task_id"])
        result["covered_by_parent_or_guardian_hours"]+=household; result["covered_by_service_hours"]+=service; result["uncovered_hours_week"]+=uncovered; result["estimated_external_cost_week"]+=cost
        if r["criticality"]=="critical": result["critical_uncovered_hours_week"]+=uncovered
        result["tasks"].append({"task_id":r["task_id"],"domain":r["domain"],"required_hours_week":req,"covered_by_parent_or_guardian_hours":household,"covered_by_service_hours":service,"uncovered_hours_week":uncovered,"criticality":r["criticality"],"guardian_required":guardian,"estimated_external_cost_week":cost})
    result["role_capacity_remaining_hours_week"]=remaining
    result["estimated_external_cost_26_week_proxy"]=result["estimated_external_cost_week"]*26
    result["coverage_complete"]=result["uncovered_hours_week"]<=1e-9 and not result["guardian_coverage_gaps"]
    result["warning"]="Role capacity is shared across tasks in priority order, but weekly totals do not prove a workable timetable, 24/7 coverage, overnight supervision, rest, leave, fatigue management or confirmed provider availability. Abstract roles are not named people or legal appointments."
    return result
def self_test():
    tasks=[{"task_id":"CHILD","domain":"child_supervision","required_hours_week":"20","primary_role":"parent_a","backup_role":"trusted_guardian","backup_hourly_cost":"0","criticality":"critical","guardian_required":"1"},{"task_id":"ANIMAL","domain":"animal_observation","required_hours_week":"7","primary_role":"parent_b","backup_role":"care_provider","backup_hourly_cost":"20","criticality":"critical","guardian_required":"0"},{"task_id":"MAINT","domain":"routine_maintenance","required_hours_week":"4","primary_role":"parent_a","backup_role":"maintenance_contractor","backup_hourly_cost":"30","criticality":"high","guardian_required":"0"}]
    caps={"trusted_guardian":15,"care_provider":5,"maintenance_contractor":5}; x=evaluate(tasks,"both_parents_absent",caps)
    assert x["guardian_coverage_gaps"]==["CHILD"] and x["critical_uncovered_hours_week"]==7
    assert x["covered_by_service_hours"]==9 and x["uncovered_hours_week"]==7
    assert x["role_capacity_remaining_hours_week"]["maintenance_contractor"]==1
    assert x["estimated_external_cost_week"]==220
    print("SELF-TEST PASS: shared role capacity, critical-first allocation, guardian-only coverage, service limits, uncovered workload and cost calculation")
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("csv_file",nargs="?",type=Path);p.add_argument("--role-capacity-csv",type=Path);p.add_argument("--self-test",action="store_true");p.add_argument("--output",type=Path);a=p.parse_args()
    if a.self_test:self_test();return 0
    if not a.csv_file or not a.role_capacity_csv:p.error("csv_file and --role-capacity-csv are required unless --self-test")
    tasks=read_tasks(a.csv_file);caps=read_capacities(a.role_capacity_csv)
    result={"model":"WLL care and maintenance coverage screening 0.2.0","scenarios":[evaluate(tasks,s,caps[s]) for s in sorted(SCENARIOS)]}
    rendered=json.dumps(result,indent=2)
    if a.output:a.output.write_text(rendered+"\n",encoding="utf-8")
    else:print(rendered)
    return 0
if __name__=="__main__":raise SystemExit(main())

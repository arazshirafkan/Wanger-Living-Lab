#!/usr/bin/env python3
"""Time-window care coverage validator with one-resource-per-overlapping-slot matching.

Use pseudonymous resource IDs only. Never commit a real household roster.
"""
from __future__ import annotations
import argparse,csv,json
from collections import defaultdict
from datetime import datetime
from pathlib import Path
GUARDIAN_ROLES={"parent_a","parent_b","trusted_guardian"}
TASK_FIELDS={"slot_id","task_id","start_iso","end_iso","criticality","guardian_required","required_people","eligible_roles"}
AVAIL_FIELDS={"resource_id","role","start_iso","end_iso"}
def instant(value,row,label):
    try: dt=datetime.fromisoformat(value.replace("Z","+00:00"))
    except ValueError as e: raise ValueError(f"Row {row}: {label} must be ISO-8601") from e
    if dt.tzinfo is None or dt.utcoffset() is None: raise ValueError(f"Row {row}: {label} must include timezone offset")
    return dt
def load_csv(path,required):
    with path.open(newline="",encoding="utf-8-sig") as f:
        reader=csv.DictReader(f); missing=required-set(reader.fieldnames or [])
        if missing: raise ValueError("Missing columns: "+", ".join(sorted(missing)))
        rows=list(reader)
    if not rows: raise ValueError(f"{path}: no rows")
    return rows
def load_tasks(path):
    rows=load_csv(path,TASK_FIELDS); seen=set(); tasks=[]
    for i,r in enumerate(rows,1):
        if not r["slot_id"] or r["slot_id"] in seen: raise ValueError(f"Task row {i}: slot_id must be unique")
        seen.add(r["slot_id"]); start=instant(r["start_iso"],i,"start_iso"); end=instant(r["end_iso"],i,"end_iso")
        if end<=start: raise ValueError(f"Task row {i}: end must be after start")
        if r["criticality"] not in {"critical","high","normal"}: raise ValueError(f"Task row {i}: invalid criticality")
        if r["guardian_required"] not in {"0","1"}: raise ValueError(f"Task row {i}: guardian_required must be 0 or 1")
        people=int(r["required_people"])
        if people<1 or people>20: raise ValueError(f"Task row {i}: required_people must be 1..20")
        roles={x.strip() for x in r["eligible_roles"].split(";") if x.strip()}
        if not roles: raise ValueError(f"Task row {i}: eligible_roles cannot be empty")
        if r["guardian_required"]=="1": roles &= GUARDIAN_ROLES
        tasks.append({**r,"start":start,"end":end,"required_people":people,"roles":roles})
    return tasks
def load_availability(path):
    rows=load_csv(path,AVAIL_FIELDS); result=[]
    for i,r in enumerate(rows,1):
        if not r["resource_id"] or not r["role"]: raise ValueError(f"Availability row {i}: resource_id and role required")
        start=instant(r["start_iso"],i,"start_iso"); end=instant(r["end_iso"],i,"end_iso")
        if end<=start: raise ValueError(f"Availability row {i}: end must be after start")
        result.append({**r,"start":start,"end":end})
    return result
def maximum_matching(demands,resources):
    """Kuhn augmenting-path matching: demand index -> unique resource ID."""
    resource_to_demand={}
    def visit(di,seen):
        for rid in demands[di]["candidates"]:
            if rid in seen: continue
            seen.add(rid)
            if rid not in resource_to_demand or visit(resource_to_demand[rid],seen):
                resource_to_demand[rid]=di
                return True
        return False
    order=sorted(range(len(demands)),key=lambda i:(0 if demands[i]["guardian_required"] else 1,len(demands[i]["candidates"]),demands[i]["priority"],demands[i]["slot_id"]))
    for di in order: visit(di,set())
    return {di:rid for rid,di in resource_to_demand.items()}
def validate(tasks,availability):
    boundaries=sorted({x for t in tasks for x in (t["start"],t["end"])}|{x for a in availability for x in (a["start"],a["end"])})
    task_covered=defaultdict(float); task_required=defaultdict(float); gaps=[]; segment_results=[]
    for start,end in zip(boundaries,boundaries[1:]):
        if end<=start: continue
        active=[t for t in tasks if t["start"]<=start and t["end"]>=end]
        if not active: continue
        available={}
        for a in availability:
            if a["start"]<=start and a["end"]>=end:
                available.setdefault(a["resource_id"],set()).add(a["role"])
        demands=[]
        for t in active:
            duration=(end-start).total_seconds()/3600
            task_required[t["slot_id"]]+=duration*t["required_people"]
            for n in range(t["required_people"]):
                candidates=sorted(rid for rid,roles in available.items() if roles & t["roles"])
                demands.append({"slot_id":t["slot_id"],"unit":n+1,"candidates":candidates,"guardian_required":t["guardian_required"]=="1","priority":{"critical":0,"high":1,"normal":2}[t["criticality"]]})
        matched=maximum_matching(demands,available)
        duration=(end-start).total_seconds()/3600
        covered_by_slot=defaultdict(int)
        for di,rid in matched.items(): covered_by_slot[demands[di]["slot_id"]]+=1
        for t in active:
            got=covered_by_slot[t["slot_id"]]; need=t["required_people"]
            task_covered[t["slot_id"]]+=duration*got
            if got<need:
                gaps.append({"slot_id":t["slot_id"],"task_id":t["task_id"],"start_iso":start.isoformat(),"end_iso":end.isoformat(),"required_people":need,"covered_people":got,"uncovered_person_hours":round(duration*(need-got),4),"guardian_required":t["guardian_required"]=="1"})
        segment_results.append({"start_iso":start.isoformat(),"end_iso":end.isoformat(),"active_task_units":len(demands),"available_resources":len(available),"matched_units":len(matched)})
    summaries=[]
    for t in tasks:
        required=task_required[t["slot_id"]]; covered=task_covered[t["slot_id"]]
        summaries.append({"slot_id":t["slot_id"],"task_id":t["task_id"],"required_person_hours":round(required,4),"covered_person_hours":round(covered,4),"uncovered_person_hours":round(max(0,required-covered),4),"coverage_fraction":round(covered/required,4) if required else 1.0,"guardian_required":t["guardian_required"]=="1"})
    return {"model":"WLL time-window care coverage validator 0.1.0","status":"PASS" if not gaps else "GAPS_FOUND","summary":{"task_slots":len(tasks),"time_segments_checked":len(segment_results),"uncovered_person_hours":round(sum(x["uncovered_person_hours"] for x in summaries),4),"guardian_gap_segments":sum(1 for g in gaps if g["guardian_required"]),"complete":not gaps},"tasks":summaries,"gaps":gaps,"segments":segment_results,"warning":"Pseudonymous resource IDs represent distinct people/resources, not confirmed real availability. The validator checks only supplied time windows; it does not establish legal guardianship, competence, safe staffing ratios, rest rules, travel time, emergency response, consent or real-world acceptance."}
def self_test():
    def dt(h): return f"2027-01-04T{h:02d}:00:00+00:00"
    tasks=[{"slot_id":"child","task_id":"child-supervision","start":datetime.fromisoformat(dt(8)),"end":datetime.fromisoformat(dt(10)),"criticality":"critical","guardian_required":"1","required_people":1,"roles":GUARDIAN_ROLES}]
    av=[{"resource_id":"guardian-01","role":"trusted_guardian","start":datetime.fromisoformat(dt(8)),"end":datetime.fromisoformat(dt(10))},{"resource_id":"provider-01","role":"care_provider","start":datetime.fromisoformat(dt(8)),"end":datetime.fromisoformat(dt(10))}]
    x=validate(tasks,av); assert x["summary"]["complete"] and x["summary"]["uncovered_person_hours"]==0
    tasks.append({"slot_id":"animal","task_id":"animal-check","start":datetime.fromisoformat(dt(8)),"end":datetime.fromisoformat(dt(10)),"criticality":"critical","guardian_required":"0","required_people":1,"roles":{"trusted_guardian","care_provider"}})
    y=validate(tasks,[av[0]]); assert y["summary"]["uncovered_person_hours"]==2
    z=validate(tasks,[a for a in av if a["role"]=="care_provider"]); assert z["summary"]["guardian_gap_segments"]==1
    print("SELF-TEST PASS: overlapping demand, unique resource matching, guardian-only eligibility and uncovered time")
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("task_slots_csv",nargs="?",type=Path);p.add_argument("--availability-csv",type=Path);p.add_argument("--self-test",action="store_true");p.add_argument("--output",type=Path);a=p.parse_args()
    if a.self_test:self_test();return 0
    if not a.task_slots_csv or not a.availability_csv:p.error("task_slots_csv and --availability-csv are required unless --self-test")
    result=validate(load_tasks(a.task_slots_csv),load_availability(a.availability_csv)); rendered=json.dumps(result,indent=2)
    if a.output:a.output.write_text(rendered+"\n",encoding="utf-8")
    else:print(rendered)
    return 0
if __name__=="__main__":raise SystemExit(main())

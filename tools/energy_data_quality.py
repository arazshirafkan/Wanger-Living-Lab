#!/usr/bin/env python3
"""Provenance and interval-quality checks for site energy time-series data."""
from __future__ import annotations
import argparse,csv,json,math
from datetime import datetime
from pathlib import Path
REQUIRED={"timestamp","total_load_kwh","critical_load_kwh","pv_kwh","grid_available","interval_minutes","timezone","source_id","evidence_status"}
def check(path,expected_interval_minutes=None):
    with path.open(newline="",encoding="utf-8-sig") as f:
        reader=csv.DictReader(f); missing=REQUIRED-set(reader.fieldnames or [])
        if missing: raise ValueError("Missing columns: "+", ".join(sorted(missing)))
        rows=list(reader)
    if not rows: raise ValueError("No data rows")
    parsed=[]; issues=[]; intervals=set();statuses=set()
    for i,r in enumerate(rows,1):
        try: stamp=datetime.fromisoformat(r["timestamp"].replace("Z","+00:00"))
        except ValueError: raise ValueError(f"Row {i}: timestamp must be ISO-8601")
        if stamp.tzinfo is None or stamp.utcoffset() is None: raise ValueError(f"Row {i}: timestamp must include timezone offset")
        try: mins=int(r["interval_minutes"]); values=[float(r[k]) for k in ("total_load_kwh","critical_load_kwh","pv_kwh")]
        except ValueError: raise ValueError(f"Row {i}: invalid numeric value")
        if mins<=0: raise ValueError(f"Row {i}: interval_minutes must be positive")
        if not all(math.isfinite(v) for v in values) or min(values)<0 or values[1]>values[0]: raise ValueError(f"Row {i}: invalid or non-finite load/PV values")
        if r["grid_available"] not in {"0","1"}: raise ValueError(f"Row {i}: grid_available must be 0 or 1")
        if not r["timezone"] or not r["source_id"]: raise ValueError(f"Row {i}: timezone and source_id are mandatory")
        if r["evidence_status"] not in {"measured","estimated","synthetic"}: raise ValueError(f"Row {i}: evidence_status must be measured, estimated or synthetic")
        if r["evidence_status"]=="measured" and r["source_id"].lower() in {"synthetic","placeholder","unknown","none"}: raise ValueError(f"Row {i}: measured data needs a traceable source_id")
        intervals.add(mins);statuses.add(r["evidence_status"]);parsed.append((stamp,mins,i))
    if len(intervals)!=1: issues.append({"severity":"ERROR","issue":"mixed_interval_lengths","values":sorted(intervals)})
    if expected_interval_minutes and intervals!={expected_interval_minutes}: issues.append({"severity":"ERROR","issue":"unexpected_interval_length","expected":expected_interval_minutes,"actual":sorted(intervals)})
    for prev,cur in zip(parsed,parsed[1:]):
        if cur[0]<=prev[0]: issues.append({"severity":"ERROR","issue":"timestamps_not_strictly_increasing","rows":[prev[2],cur[2]]})
        else:
            delta=(cur[0]-prev[0]).total_seconds()/60
            if delta!=prev[1]: issues.append({"severity":"WARNING","issue":"gap_or_overlap_between_intervals","rows":[prev[2],cur[2]],"expected_minutes":prev[1],"actual_minutes":delta})
    if len({x[0] for x in parsed})!=len(parsed): issues.append({"severity":"ERROR","issue":"duplicate_timestamps"})
    return {"model":"WLL energy data quality check 0.1.0","row_count":len(rows),"interval_minutes":sorted(intervals),"evidence_statuses":sorted(statuses),"measured_rows":sum(1 for r in rows if r["evidence_status"]=="measured"),"issues":issues,"pass":not any(x["severity"]=="ERROR" for x in issues),"warning":"A clean data-quality report does not validate meter accuracy, sensor calibration, representativeness, PV model quality, electrical design or safety. Retain source records and independent meter reconciliation."}
def self_test():
    from tempfile import TemporaryDirectory
    from pathlib import Path
    header="timestamp,total_load_kwh,critical_load_kwh,pv_kwh,grid_available,interval_minutes,timezone,source_id,evidence_status\n"
    good=header+"2027-01-01T00:00:00+00:00,1,0.5,0,1,60,UTC,meter-A,measured\n2027-01-01T01:00:00+00:00,1.2,0.6,0,1,60,UTC,meter-A,measured\n"
    with TemporaryDirectory() as d:
        p=Path(d)/"good.csv";p.write_text(good);assert check(p,60)["pass"]
        p.write_text(good.replace("01:00:00","02:00:00"));assert any(x["issue"]=="gap_or_overlap_between_intervals" for x in check(p)["issues"])
        p.write_text(good.replace("meter-A","synthetic")); 
        try: check(p)
        except ValueError: pass
        else: raise AssertionError("measured data without traceable source must be rejected")
    print("SELF-TEST PASS: timezone-aware timestamps, interval gaps, provenance and measured-source validation")
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("csv_file",nargs="?",type=Path);p.add_argument("--expected-interval-minutes",type=int);p.add_argument("--self-test",action="store_true");p.add_argument("--output",type=Path);a=p.parse_args()
    if a.self_test:self_test();return 0
    if not a.csv_file:p.error("csv_file required unless --self-test")
    result=check(a.csv_file,a.expected_interval_minutes);rendered=json.dumps(result,indent=2)
    if a.output:a.output.write_text(rendered+"\n",encoding="utf-8")
    else:print(rendered)
    return 0 if result["pass"] else 2
if __name__=="__main__":raise SystemExit(main())

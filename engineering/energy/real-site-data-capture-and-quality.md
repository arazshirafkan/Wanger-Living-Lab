# Real-Site Energy Data Capture and Quality Gate
Status: TEMPLATE / PROPOSED — no site data collected.

## Objective
Replace synthetic demand and PV inputs only with traceable, timestamped records. This protocol does not authorize installation of meters or electrical work.

## Required dataset
Use `tools/data/energy-data-quality-sample.csv` as a schema example. Required columns:
- `timestamp`: ISO-8601 timestamp with explicit UTC offset.
- `total_load_kwh`, `critical_load_kwh`, `pv_kwh`: energy per interval, not instantaneous kW.
- `grid_available`: 0/1 for the interval.
- `interval_minutes`: duration represented by the row.
- `timezone`: named local timezone, not just an offset, in site records.
- `source_id`: pseudonymous meter/source identifier tied to a private evidence register.
- `evidence_status`: measured, estimated or synthetic.

## Measurement protocol
1. Define critical loads by consequence-of-loss analysis with the co-owners and qualified electrical designer. Do not put personal medical details in the public repo.
2. Collect whole-site and relevant submeter data at a consistent interval, preferably 15 minutes or finer where the meter supports it.
3. Cover representative seasonal operation, occupancy patterns, weekends, greenhouse loads and unusual weather. A short sample is not an annual profile.
4. Record meter model, calibration/accuracy evidence, installation location, CT orientation, sampling interval, clock synchronization and data gaps in a private evidence register.
5. Reconcile interval totals against utility bills/meter readings over the same period. Investigate unexplained differences.
6. Obtain PV production from a revenue-grade/validated meter where available; distinguish measured production from modeled yield.
7. Keep raw source exports immutable. Store derived/cleaned datasets separately with transformation script, version and reviewer.
8. Remove names, exact property address, account numbers, serial numbers and personal routines before any public publication.

## Automated checks
Run:
```bash
python tools/energy_data_quality.py --self-test
python tools/energy_data_quality.py tools/data/energy-data-quality-sample.csv --expected-interval-minutes 60
```
The checker validates schema, timezone-aware timestamps, ordering, duplicate timestamps, interval consistency, provenance fields and obvious energy-value errors. Gaps are warnings requiring review; schema/ordering/provenance errors fail the check.

## Evidence classes
- MEASURED: traceable meter/sensor record with method and source.
- ESTIMATED: modeled or inferred value with a cited method and uncertainty.
- SYNTHETIC: test fixture only; never site evidence.

## Acceptance gate
Do not use the data for sizing until a qualified reviewer signs off on source integrity, seasonal representativeness, critical-load classification, utility reconciliation, PV yield basis and uncertainty. This repository's synthetic CSV is solely a test fixture.

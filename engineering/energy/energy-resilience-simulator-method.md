# Energy Resilience Simulator — Method and Limits
Status: PROPOSED · Screening only · No equipment size approved.

## Purpose and boundary
The Python tool performs chronological interval-by-interval energy accounting for critical/flexible household loads, PV, grid availability and a battery with an operating reserve. It exposes the relationship between outage sequence, load priority, storage, charge/discharge power and PV availability. It does not model electrical protection, wiring, inverter topology, phase balance, motor-start surge, battery thermal behavior, degradation, fire safety, generator dynamics or grid interconnection.

## Input contract
CSV columns: timestamp, total_load_kwh, critical_load_kwh, pv_kwh, grid_available. Each row is an equal-duration interval; grid_available is 0 or 1. Energy is kWh per interval, not kW. Interval duration is supplied separately in hours. All values must be non-negative and critical load cannot exceed total load.

## Accounting sequence
1. PV serves critical demand first.
2. Remaining PV serves flexible demand.
3. During an outage, battery output serves remaining critical demand before flexible demand, subject to usable state of charge, discharge efficiency and power limit.
4. Unserved critical and flexible energy are reported separately. Flexible shedding must never conceal critical unmet energy.
5. PV surplus charges the battery subject to charge power, efficiency and remaining capacity.
6. During grid availability, residual demand is imported from grid; no export revenue or export limit is modeled.

## Sensitivity
Optional --sensitivity evaluates 12 cases: battery capacity multipliers 0.5/1.0/1.5 crossed with PV multipliers 0/0.5/1.0/1.5. This is a simple parameter sweep, not a probability distribution or confidence interval.

## Required real-site inputs before design use
- Timestamped whole-home and critical-load measurements, preferably 15-minute or finer where relevant.
- Seasonal PV yield or validated weather/solar model, including shading and conversion losses.
- Battery usable capacity, operating window, efficiency, temperature derating, degradation and end-of-life reserve from manufacturer data.
- Inverter continuous/surge capability, power factor, phase, motor-start and protection data.
- Grid interruption history and explicit critical-load service targets.
- Independent energy-balance check and qualified electrical engineering review.

## Interpretation
critical_service_met=true means only that the supplied time series had no unmet critical energy under this simplified model. It is not a guarantee of autonomy or safety. worst_case_critical_service_hours_before_failure is interval-based and depends on the modeled outage sequence and initial SOC.

## Acceptance and governance
Run self-test, compile check and sample CLI in CI. Validate against measured energy and independent calculations. Record data provenance, units, interval, timezone, assumptions, model version, reviewer and deviations. Never use sample defaults to purchase or size equipment. All results remain PROPOSED / NOT SITE-VALIDATED until a site and qualified reviewer are available.

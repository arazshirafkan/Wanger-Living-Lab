# Energy Sizing Workbook — Method and Data Contract
Status: PROPOSED · No calculated system size is approved.

## Workbook sheets
1. Assumptions: site, jurisdiction, climate source, tariff, grid outage data, model version, date and owner.
2. Loads: based on the load inventory template.
3. Time series: timestamped demand, PV yield, grid availability and weather data with source and interval.
4. Outage scenarios: outage duration, season, starting state of charge, retained loads and load-shed sequence.
5. Battery: nominal/usable capacity, operating window, efficiency, temperature derating, degradation and end-of-life reserve.
6. PV: monthly yield, shading, orientation, temperature, soiling and inverter losses.
7. Inverter: continuous, surge, phase, power factor and motor-start constraints.
8. Generator (optional): output derating, runtime, fuel, maintenance and emissions.
9. Cost: initial cost, replacement schedule, maintenance, fuel, tariff and disposal.
10. Results: autonomy distribution, unmet critical energy, load-shed events, annual grid import/export, lifecycle cost and sensitivity.
11. Verification: source, reviewer, independent check and model validation.

## Scenario set
- Typical day by season.
- High-demand winter and summer day.
- Grid outage at high demand.
- Multi-day low-solar period.
- Battery at end-of-life capacity.
- One inverter unavailable.
- PV unavailable.
- Generator unavailable (if included).
- Critical load increase.
- Load-shed failure.
- Monitoring/communications unavailable.

## Model rules
- Use chronological simulation where possible; daily averages hide peak and sequence effects.
- Report unmet critical load explicitly; never hide it inside an annual self-sufficiency percentage.
- Include uncertainty ranges and sensitivity to weather, degradation and occupancy.
- Validate predicted energy against utility bills and measured submeter data.
- Keep measured data, manufacturer specifications and assumptions in separate columns.
- No single point estimate should be presented without confidence bounds and scenario description.

## Acceptance output
The workbook is reviewable and reproducible; units are consistent; input sources are cited; critical scenarios are run; model results are independently checked; professional designer signs off on final equipment sizing. The workbook is not an electrical design or installation instruction.

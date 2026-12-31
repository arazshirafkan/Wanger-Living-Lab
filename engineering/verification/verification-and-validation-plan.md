# Verification and Validation Plan (VVP)
Status: PROPOSED · Applies to SRS-001 v0.4.0

## 1. Purpose
Define how the project will demonstrate that requirements are correctly implemented (verification) and that the resulting home meets resident and caregiver needs (validation).

## 2. Evidence hierarchy
1. Applicable law, regulator guidance and recognized standards.
2. Qualified professional design review, inspection and certification.
3. Reproducible engineering analysis and validated models.
4. Controlled bench and integration tests.
5. Demonstrations and caregiver usability exercises.
6. Supplier claims and informal observations (supporting evidence only).

## 3. Methods
INSPECTION: visual or configuration inspection against a checklist.
ANALYSIS: calculations, models, FMEA, load/water balances and sensitivity analysis.
DEMONSTRATION: show an operation in a defined scenario.
TEST: controlled procedure with recorded input, expected result and actual result.
REVIEW: structured document or design review.
PROFESSIONAL APPROVAL: sign-off by qualified and appropriately licensed professional where required.

## 4. Test levels
- T0 — document and requirements review.
- T1 — software/unit tests using simulated devices.
- T2 — isolated bench tests with no animals or live household safety dependency.
- T3 — subsystem integration tests in a controlled environment.
- T4 — site commissioning and professional inspections.
- T5 — operational drills with residents and trained caregivers.

## 5. Mandatory failure scenarios to test
Internet outage; local server outage; network switch outage; controller restart; sensor stuck/high/low/disconnected; actuator jam; mains outage; battery low/fault; alert delivery failure; backup restore; unauthorized access attempt; leak/overflow detection; loss of pump/aeration in an empty test rig; feeder jam using test material; climate-control failure using simulation or empty greenhouse.

Tests involving living animals, potable water, mains electricity, fire systems or structural systems require specialist design and safeguards. Never deliberately expose residents, animals or property to hazardous failure merely to prove a requirement.

## 6. Test record template
Test ID; linked requirement IDs; hazard IDs; objective; preconditions; equipment/software versions; test environment; procedure; expected result; actual result; logs/photos where safe; pass/fail/blocked; defects; tester; reviewer; date; retest reference.

## 7. Acceptance rules
- A requirement is VERIFIED only when its approved acceptance criteria are met and evidence is reviewed.
- A simulation does not verify physical safety or legal compliance.
- C0/C1 requirements require independent review; professional approval is mandatory where law or technical competence requires it.
- Failed, blocked or unexecuted tests remain visible; do not relabel them as passed.
- A change to hardware, firmware, configuration or environment may require regression testing.

## 8. Validation with people
Test interfaces and handover materials with people who did not design the system. Include a non-technical caregiver. Measure task completion, errors, time, confidence and escalation correctness. Do not use children as safety-test subjects. Family experience validation must respect consent, privacy and optional participation.

## 9. Release gates
Gate A: requirements baseline reviewed.
Gate B: hazards and architecture reviewed.
Gate C: subsystem test evidence complete.
Gate D: integrated failure tests and backup recovery passed.
Gate E: professional inspections and commissioning complete.
Gate F: caregivers trained and operations pack accepted.
No physical deployment or animal stocking is authorized by this plan.


## 10. Energy simulator verification
The repository screening tool is `tools/energy_simulator.py`; its input contract and limitations are documented in `tools/README.md`.

Required software checks before model use:
- Run `python tools/energy_simulator.py --self-test` and retain the output.
- Run the committed synthetic sample with `--interval-hours 6`; confirm separate winter-demo and summer-demo summaries.
- Confirm invalid CSV rows (negative energy, critical load greater than total load, grid flag outside 0/1) are rejected.
- Confirm the result reports unmet critical energy explicitly and respects the minimum battery state of charge and charge/discharge power limits.
- Independently review energy balance and units before accepting any result.

Model validation for a real site remains BLOCKED until measured or sourced time-series data, utility-meter reconciliation, battery/inverter manufacturer data, weather/yield inputs and independent engineering review are available. Synthetic sample success does not verify physical performance, electrical safety, autonomy or equipment sizing.


## 11. Water balance model verification
Tool: `tools/water_balance_simulator.py`; interface: `tools/water-model-README.md`.
- Run `python tools/water_balance_simulator.py --self-test`.
- Confirm first-flush diversion is applied once per rainfall event, tank capacity/overflow is respected and storage never becomes negative.
- Confirm potable demand is reported but never served by the rain tank, and aquaponics makeup remains a separate stream.
- Confirm invalid runoff coefficient and negative demand/rainfall inputs are rejected.
- Validate with local daily rainfall, surveyed catchment area, measured end-use demand and actual tank geometry. This model does not certify water quality or plumbing safety.

## 12. House and greenhouse climate model verification
Tool: `tools/climate_simulator.py`; interface: `tools/climate-model-README.md`.
- Run `python tools/climate_simulator.py --self-test`.
- Run house and greenhouse datasets separately using zone-specific thermal mass, envelope UA, ventilation, solar gain, moisture generation and setpoints.
- Check psychrometric round-trip, heating/cooling response, humidity bounds, dehumidification limits and condensation warning behavior.
- Compare outputs with calibrated temperature/RH sensors and independent building-services calculations before design use.
- Synthetic data does not validate overheating, crop suitability, ventilation compliance, mold risk, HVAC capacity or animal welfare.

## 13. Digital architecture verification
- Review trust boundaries and confirm no direct public route to C0/C1 controls.
- Demonstrate local fallback with internet, general server and integration bus independently disconnected.
- Verify stale telemetry is surfaced as unknown/fault, not normal.
- Test least privilege, caregiver expiry, admin elevation, device revocation, offline backup restoration and external-egress denial.
- Complete professional review for interfaces to certified life-safety, electrical, water and HVAC systems.


## 14. Combined outage and continuity verification

The controlled scenario catalogue is maintained in `engineering/failure-analysis/failure-drill-plan.md`; the response baseline is `engineering/failure-analysis/combined-outage-response-matrix.md`.

- DR-013..DR-025 are proposed scenarios and remain NOT RUN until a safe environment and reviewer are available.
- Each scenario must link to its FMEA mode(s), hazard(s), common-cause dependency and SRS requirement(s).
- A pass requires observed behavior, evidence capture, reviewer sign-off and no violation of the safety boundary.
- Caregiver handover passes only after explicit acceptance by the receiving responsible adult. Notification delivery/read receipt is insufficient.
- Combined power/network/server/communications failures must be tested in simulation or isolated bench environments before any site commissioning.
- Any scenario involving life-safety devices, mains electricity, potable-water protection, occupied-space ventilation or animal life-support requires approved professional commissioning; no deliberate hazardous live failure is permitted.
- A failed or blocked scenario keeps linked requirements unverified and must create a corrective action and retest record.


## 15. Energy resilience simulator verification
Tool: `tools/energy_resilience_simulator.py`; method: `engineering/energy/energy-resilience-simulator-method.md`.
- Run `python tools/energy_resilience_simulator.py --self-test`.
- Run `python tools/energy_resilience_simulator.py tools/data/energy-resilience-sample.csv --battery-kwh 12 --interval-hours 1 --sensitivity --output /tmp/energy-resilience.json`.
- Confirm critical demand is served before flexible demand, unmet critical and flexible energy are distinct, SOC reserve is respected, and the 12 sensitivity cases are emitted.
- Validate interval units, chronological order, energy balance, battery efficiency and power constraints independently.
- Site validation remains BLOCKED until measured load, local solar yield, grid outage data, battery/inverter specifications and qualified electrical review exist.

## 16. Care and maintenance coverage simulator verification
Tool: `tools/care_coverage_simulator.py`; method: `engineering/continuity/continuity-capacity-and-cost-model.md`.
- Run `python tools/care_coverage_simulator.py --self-test`.
- Run the synthetic sample and inspect all three absence scenarios and 26-week cost proxies.
- Confirm guardian-required tasks cannot be outsourced when no guardian role is available.
- Confirm shared role capacities are consumed across tasks in critical/high/normal priority order, with task ID as a deterministic tie-breaker.
- Current model enforces shared weekly capacity per abstract role, but does not enforce concurrent scheduling, overnight coverage, leave, rest, fatigue or confirmed provider availability. It is not proof of a real care schedule.
- Validate private role availability, legal guardianship, service contracts and animal-care coverage with the responsible adults and qualified local professionals.

## 17. Lifecycle cost and absence continuity review
- Review `operations/absence-coverage-scenarios.md` for one-parent and both-parents-absent tabletop scenarios.
- Review `engineering/maintenance/asset-lifecycle-and-spares-template.md` for actual asset records, maintenance, spares, service alternatives and replacement reserve.
- Weekly cost times 26 is a rough six-month proxy only; quotes, travel, leave cover, emergencies, seasonal peaks, insurance, legal/professional fees and contingency are additional.
- No legal, staffing, veterinary, engineering or financial arrangement is verified by a passing software test.


## 18. Energy time-series data quality verification
Tool: tools/energy_data_quality.py; method: engineering/energy/real-site-data-capture-and-quality.md.
- Run python tools/energy_data_quality.py --self-test.
- Run the synthetic fixture with --expected-interval-minutes 60.
- Verify timezone-aware timestamps, strict ordering, interval length, duplicate detection, gap warnings, source identifiers and evidence classes.
- Measured rows with non-traceable source IDs must be rejected. Gaps require review even when the tool returns a warning rather than an error.
- Real-site validation remains BLOCKED until calibrated meter evidence, source exports, utility reconciliation, seasonal representativeness and independent review exist.

## 19. Time-window human coverage verification
Tool: tools/care_schedule_validator.py; method: engineering/continuity/time-window-care-coverage-validation.md.
- Run python tools/care_schedule_validator.py --self-test.
- Run the synthetic task-slot and availability fixtures; verify one resource cannot be assigned to simultaneous tasks and guardian-required tasks cannot be assigned to contractors.
- Confirm uncovered person-hours and guardian-gap segments are reported.
- A passing software test does not establish legal guardian status, consent, safeguarding, safe staffing ratios, rest periods, fatigue management, travel time or real availability. Real roster validation is private and remains BLOCKED.

## 20. Lifecycle cost model verification
Tool: tools/lifecycle_cost_simulator.py; method: engineering/maintenance/lifecycle-cost-model-method.md.
- Run python tools/lifecycle_cost_simulator.py --self-test.
- Run the synthetic sample for a 20-year horizon with sensitivity enabled.
- Verify blank fields are rejected, mixed currencies are rejected, household labor is separated from cash expense, and replacement/disposal events are visible.
- Independently check NPV, inflation, discount and replacement calculations.
- Actual budget approval remains BLOCKED until asset quantities, tariffs, supplier quotes, service contracts, replacement evidence and owner-approved assumptions are available.

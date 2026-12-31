# Roadmap
Status: PROPOSED. Stages advance only when evidence and approvals are ready.

## Stage 0 — Foundation (current)
Establish charter, principles, terminology and document governance. Create system context, stakeholder map, initial hazard register, FMEA, continuity architecture and energy-resilience methodology.
Exit: owner/co-owner review of charter, FMEA priorities, absence scenarios and unresolved assumptions.

## Stage 1 — Requirements and feasibility (documentation baseline drafted)
Completed at document/tooling level: SRS-001 v0.4.0; RTM; initial 24-mode FMEA; 24-entry hazard register; common-cause dependency analysis (14 shared-dependency themes); continuity architecture; family/caregiver handbook template; energy resilience architecture and sizing method; dependency-free Python screening simulator with CSV contract, synthetic seasonal demo data and self-tests; initial safe failure-drill catalogue.
Still open: owner/co-owner review; qualified safety/electrical review; jurisdiction and site selection; quantified response/autonomy targets; measured load inventory; validated models; lifecycle cost estimates.
Exit: reviewed requirements baseline, site-independent risk review, and approved feasibility plan. No procurement or construction authorization.

## Stage 2 — Digital architecture and simulations
Validate the energy, water and climate screening models against utility/meter records, local rainfall, surveyed catchment geometry, indoor/outdoor sensor records and sourced weather data. Run separate house and greenhouse climate scenarios with zone-specific parameters. Perform sensitivity runs for drought, high demand, rainfall extremes, tank capacity, heatwaves, cold spells, ventilation loss, humidity and condensation. Complete the integrated digital architecture threat and failure review. The initial combined-outage response matrix and 13 additional controlled drill cases are documented; execution and site-specific thresholds remain open. Model aquaponics only after species, scale and husbandry expertise are identified.
Exit: documented models, assumptions, sensitivity analysis and validation plan.

### Stage 2 additions — resilience, data quality and operating capacity screening
Added `tools/energy_resilience_simulator.py` with critical-load priority, flexible-load shedding, outage intervals, battery SOC reserve, PV charging and a 12-case battery/PV parameter sweep. Added `tools/care_coverage_simulator.py` for parent A / parent B / both-parents-absent scenarios, guardian-required task protection, shared role capacity across tasks and a 26-week cost proxy. The model still does not solve schedules, overnight coverage, leave or fatigue. Added privacy-safe role templates, an asset/spares register and six-month absence tabletop scenarios. All sample inputs are synthetic; local data, real caregiver availability, legal guardianship, professional review and site validation remain open. The aggregate model enforces shared weekly capacity per abstract role. A separate time-window validator checks simultaneous assignments against distinct pseudonymous resources and guardian-only duties. It still cannot verify real legal status, safe staffing ratios, rest rules, safeguarding, fatigue or actual acceptance. Added an energy data provenance/interval checker and a lifecycle cash/economic cost model with explicit evidence classes. All datasets remain synthetic.

### Stage 2 evidence-gate tooling additions
- Energy data: tools/energy_data_quality.py plus a site measurement and provenance protocol. Actual metering remains blocked until a site and safe measurement plan exist.
- Care coverage: tools/care_schedule_validator.py checks overlap and unique-resource assignment at time-window granularity. Real guardian/caregiver availability and legal acceptance remain private, external dependencies.
- Lifecycle economics: tools/lifecycle_cost_simulator.py separates cash OPEX from household labor economic cost, models replacements/disposal and supports sensitivity analysis. Actual costs remain blocked until assets, tariffs and quotes exist.
- SRS-001 advanced to v0.4.0 with WLL-CONT-015, WLL-ENE-011 and WLL-MNT-006.

## Stage 3 — Bench-scale experiments
Build small, isolated, non-life-critical prototypes. Test local automation and manual override. Conduct power, network, sensor and controller failure drills. Complete safety review before each experiment.
Exit: repeatable tests and operating procedures.

## Stage 4 — Integrated pilot
Integrate only proven subsystems. Verify interfaces, alarms, access control, backups and recovery. Conduct caregiver usability tests.
Exit: hazard controls verified; unresolved risks accepted or blocked.

## Stage 5 — Site-specific design
Confirm country, local authority, climate, geology, utilities, water, access and legal constraints. Engage licensed architects and engineers. Produce coordinated drawings, specifications and cost plan.
Exit: professional design review and explicit construction authorization.

## Stage 6 — Construction and commissioning
Build in independently testable packages. Commission and document each subsystem. Train residents and backup caregivers. Maintain as-built records and spares.
Exit: commissioning evidence and operational readiness review.

## Stage 7 — Operations and continuous improvement
Preventive maintenance, drills, incident reviews and annual cost review. Change control and lifecycle replacement planning. Retire unsafe or uneconomic systems.


## Current project holding state — ON HOLD: SITE ACQUISITION

Recorded 2026-12-31. The documentation and software foundation is sufficiently established for a controlled pause. No property has been selected, so no site-specific design or active feature expansion is scheduled. This status does not mean construction-ready, professionally approved or field-validated.

- **Maintenance-only while on hold:** fix defects, preserve CI/reproducibility, correct documentation and record material research with sources. Avoid speculative feature expansion.
- **Deferred:** site surveys, jurisdictional review, measured energy/water/climate inputs, site-calibrated models, professional coordinated design, real caregiver/guardian confirmation, vendor quotations, approved budget, physical pilots, procurement and construction.
- **Reactivation:** requires an explicit owner request plus a selected property or defined shortlist, jurisdiction, available survey/utility evidence, an initial approved budget range and agreement on professional/site reviews.
- **Approval boundary:** reactivation authorizes feasibility work only. Purchases, paid services, external hosting, DNS changes, installation and construction still require separate explicit written approval.

See [PROJECT_HOLD_AND_REACTIVATION.md](PROJECT_HOLD_AND_REACTIVATION.md) for the complete holding decision and reactivation checklist.

## Next evidence gates
- Replace synthetic energy data with measured load and sourced PV/grid interruption data; independently reconcile energy balance.
- Confirm role capacity and availability privately; add shared-person capacity, concurrency, overnight, leave and respite constraints before relying on coverage totals.
- Obtain jurisdiction-specific legal advice for guardianship and care arrangements; confirm animal-care coverage with competent providers.
- Build asset-level lifecycle cost and spares records only after actual equipment is selected.
- Validate costs with real quotes and include contingency, replacement and owner labor.

## Gate rule
No stage advances solely because a calendar date has arrived. Safety, evidence, budget and owner approval are mandatory gates.

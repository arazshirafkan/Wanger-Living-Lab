# Open Decisions, Assumptions and Constraints Register
Status: DRAFT · Updated: 2026-12-31

This register prevents unknown facts from silently becoming design assumptions.

| ID | Type | Open item | Why it matters | Owner / next action | Status |
|---|---|---|---|---|---|
| ODC-001 | Decision | Country and legal jurisdiction of property | Building, electrical, water, privacy and animal laws | Owner: decide when shortlist exists | OPEN |
| ODC-002 | Input | Climate zone and extreme weather | HVAC, greenhouse, water and energy sizing | Research after candidate region | OPEN |
| ODC-003 | Input | Site area, orientation, topography and soil | Layout, drainage, solar, foundations and growing | Site survey later | OPEN |
| ODC-004 | Input | Household occupancy and future accessibility needs | Space, controls and continuity | Co-owners review | OPEN |
| ODC-005 | Decision | Target budget and lifecycle cost ceiling | Scope and technology choices | Owner approval required | OPEN |
| ODC-006 | Decision | Desired autonomy duration for essential loads | Battery/generator and operating costs | Define after load inventory | OPEN |
| ODC-007 | Input | Utility availability and outage profile | Resilience design | Local utility/site research | OPEN |
| ODC-008 | Decision | Water sources and permitted reuse | Plumbing and water treatment | Local authority/professional review | OPEN |
| ODC-009 | Decision | Whether aquaponics is worth its labor and risk | Animal welfare, energy and maintenance | Feasibility study before species choice | OPEN |
| ODC-010 | Decision | Animal species, count and habitat | Welfare, legal status, space and care | No acquisition before expert review | OPEN |
| ODC-011 | Decision | Greenhouse sizes and intended crops | Structure, climate and labor | Horticultural study | OPEN |
| ODC-012 | Decision | Local compute hardware and automation stack | Privacy, support and maintainability | Bench evaluation only | OPEN |
| ODC-013 | Decision | Remote alerts versus strict no-egress privacy | Remote support needs some approved communication path | Threat model and co-owner consent | OPEN |
| ODC-014 | Input | Caregiver availability, training and service coverage | Founder independence | Private family continuity planning | OPEN |
| ODC-015 | Decision | RTO/RPO and alert response targets per service | Recovery and operations | Derive from hazard analysis | OPEN |
| ODC-016 | Constraint | Public Git repository | Must exclude private household/security data | Maintain release checklist | ACTIVE |
| ODC-017 | Constraint | No spending, paid services, hosting or DNS changes without written approval | Financial and operational control | Applies to all phases | ACTIVE |
| ODC-018 | Constraint | No physical installation or animal stocking during documentation phase | Prevent premature deployment | Applies until separate approval | ACTIVE |
| ODC-019 | Assumption | Local-first is preferred for core control | Reduces cloud dependency | Validate against use cases | PROVISIONAL |
| ODC-020 | Assumption | Human care remains available for children and animals | Essential ethical/safety boundary | Must be formalized privately | REQUIRED, NOT VERIFIED |
| ODC-021 | Input | Local daily rainfall, catchment geometry, runoff behavior and end-use demand profiles | Rainwater yield/storage feasibility | Populate water model only after region/site and meter data exist | OPEN |
| ODC-022 | Input | Separate measured house/greenhouse temperature, humidity, ventilation, solar transmission and moisture-generation profiles | Zone-specific climate feasibility | Calibrate separate model inputs after climate/site shortlist | OPEN |
| ODC-023 | Input | Timestamped whole-site and critical-load measurements, PV production evidence, grid outage history and meter accuracy records | Energy model validation and autonomy analysis | Collect only after a candidate site and safe metering plan exist; retain source exports privately | BLOCKED: NO SITE DATA |
| ODC-024 | Input | Actual individual caregiver availability, accepted time windows, legal eligibility, rest and respite coverage | Prevents overlapping assignments and false continuity confidence | Co-owners and responsible adults to complete a private roster; local legal/safeguarding review | BLOCKED: PRIVATE HUMAN INPUT |
| ODC-025 | Input | Asset quantities, supplier quotations, local tariffs, service contracts, replacement intervals, disposal and maintenance costs | Credible lifecycle cost and operating budget | Populate from selected assets and traceable local evidence | BLOCKED: NO ASSETS / QUOTES |
| ODC-026 | Decision | Budget currency, analysis horizon, discount/inflation assumptions and household-labor valuation | Comparable and transparent lifecycle economics | Co-owners approve assumptions before any budget baseline | OPEN |
| ODC-027 | Decision | Critical-load autonomy targets and maximum tolerable interruption by service | Battery/PV sizing and safe fallback | Define after approved load inventory and hazard review | OPEN |

## Decision record template
Decision ID; question; options; evaluation criteria; evidence; cost and maintenance implications; safety/privacy implications; decision; approver; date; revisit trigger.

## Assumption control
Every assumption must have an owner, evidence needed, due gate and consequence if false. If an assumption is disproven, update affected requirements, risks, models and ADRs.

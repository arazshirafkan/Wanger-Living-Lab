# Requirements Traceability Matrix (RTM)
Status: DRAFT · Baseline: SRS-001 v0.4.0

This matrix links each requirement to a design domain, hazard themes and intended verification evidence. Hazard IDs refer to `engineering/failure-analysis/initial-hazard-register.md`. A blank or TBD mapping is a gap to resolve, not proof of no risk.

| Requirement ID | Design domain | Hazard linkage | Verification | Evidence artifact |
|---|---|---|---|---|
| WLL-CONT-001 | Continuity | H-008 | D | Caregiver scenario report; family/caregiver handbook usability test |
| WLL-CONT-002 | Continuity | H-008 | R/D | Absence scenario pack |
| WLL-CONT-003 | Family/Continuity | H-008 | R | Private guardianship plan review |
| WLL-CONT-004 | Operations | H-002,H-003,H-005,H-006,H-009 | R/D | Procedure set, family/caregiver handbook and drill records |
| WLL-CONT-005 | Continuity | H-008,H-022 | R/D | Role coverage, explicit handover acceptance, caregiver handbook and training log |
| WLL-CONT-006 | Security/Operations | H-007 | T | Caregiver permission test |
| WLL-CONT-007 | Smart Home | H-006,H-010 | D | Status summary test |
| WLL-CONT-008 | Operations | H-006 | I | Offline/printed pack inspection; family/caregiver handbook |
| WLL-CONT-009 | Operations | H-001,H-002,H-003,H-005 | D | Caregiver usability report against family/caregiver handbook |
| WLL-RES-001 | All critical domains | H-001 to H-010 | A/T | Hazard analysis and failure test records |
| WLL-RES-002 | Architecture | H-006,H-010 | A/T | Dependency and outage test |
| WLL-RES-003 | Hardware/Operations | H-001,H-002,H-003,H-005 | I/D | Manual override inspection |
| WLL-RES-004 | Architecture | H-001 to H-024 | A | FMEA-001 and common-cause dependency analysis |
| WLL-RES-005 | Operations | H-002,H-003,H-005,H-006 | D | Recovery drill |
| WLL-RES-006 | Energy | H-001,H-002,H-005 | T | Load-shed test |
| WLL-RES-007 | Alerts/Continuity | H-002,H-003,H-005,H-009 | T | Alarm escalation test |
| WLL-RES-008 | Energy | H-001,H-002,H-005 | A/T | Backup sizing and autonomy test |
| WLL-HOM-001 | Smart Home | H-006 | T | Internet-isolation test |
| WLL-HOM-002 | Smart Home | H-001,H-006 | T | Controller shutdown test |
| WLL-HOM-003 | Smart Home | H-006 | I/D | Manual control demonstration |
| WLL-HOM-004 | UX | H-006,H-010 | D | Usability report |
| WLL-HOM-005 | Security | H-007 | T | Audit-log test |
| WLL-HOM-006 | Procurement/Architecture | H-006,H-007 | R | Platform evaluation |
| WLL-HOM-007 | Local Control Architecture | H-006,H-016 | A/T | Integrated digital architecture and controller isolation test |
| WLL-HOM-008 | Observability/Data Quality | H-006,H-017 | T | Stale, missing and implausible telemetry tests |
| WLL-ENE-001 | Energy | H-001,H-002,H-005 | A | Approved load inventory |
| WLL-ENE-002 | Energy | H-001,H-002 | R | Load-tier schedule |
| WLL-ENE-003 | Electrical | H-001 | P | Licensed design/inspection certificate |
| WLL-ENE-004 | Energy | H-001,H-002,H-005 | A/T | Outage and fault commissioning records |
| WLL-ENE-005 | Energy/Data | H-007 | D/R | Metering and privacy review |
| WLL-ENE-006 | Energy | H-001,H-002,H-011,H-012,H-013,H-014,H-015 | A/T | Python energy simulator, CSV input evidence, seasonal scenario outputs and independent model review |
| WLL-WAT-001 | Plumbing | H-004 | P/I | Plumbing design and inspection |
| WLL-WAT-002 | Water | H-004 | I | Label and separation inspection |
| WLL-WAT-003 | Water | H-003 | T | Leak/overflow test |
| WLL-WAT-004 | Water | H-003,H-007 | D | Metering demonstration |
| WLL-WAT-005 | Water | H-004 | P/R | Treatment validation and lab records |
| WLL-WAT-006 | Water/Resource Modeling | H-003,H-004 | A | Water balance simulator, local rainfall series, catchment and measured demand evidence |
| WLL-WAT-007 | Water/Architecture | H-004 | R/P | Water stream boundary review and plumbing professional approval |
| WLL-CLM-001 | HVAC | H-005 | P/T | Professional design and commissioning |
| WLL-CLM-002 | HVAC/Controls | H-005,H-006 | T | Sensor/actuator fault test |
| WLL-CLM-003 | Building Design | H-005 | A | Passive-design analysis |
| WLL-CLM-004 | Climate/Greenhouse | H-005,H-006 | A | Separate house/greenhouse climate model runs and seasonal inputs |
| WLL-CLM-005 | Climate/Building Physics | H-005,H-006 | A/T | Humidity/condensation screening, measured sensor comparison and professional review |
| WLL-GRN-001 | Greenhouse | H-005,H-006 | A/T | Climate failure test |
| WLL-GRN-002 | Horticulture | TBD | R | Crop/season plan |
| WLL-GRN-003 | Habitat/Greenhouse | H-005,H-008 | P/R | Species welfare review |
| WLL-AQU-001 | Aquaponics | H-002,H-008 | P/R | Pre-stocking readiness sign-off |
| WLL-AQU-002 | Aquaponics/Energy | H-002,H-001 | T | Non-harmful failure drill |
| WLL-AQU-003 | Aquaponics | H-002 | T/R | Calibration and manual test log |
| WLL-AQU-004 | Aquaponics/Water | H-004 | P/I | Separation inspection |
| WLL-ANI-001 | Animal Care | H-008,H-009 | P/R | Species welfare dossier |
| WLL-ANI-002 | Animal Care/Operations | H-008,H-009 | D/R | Caregiver routine drill |
| WLL-ANI-003 | Animal Care/Controls | H-009 | T | Feeder/waterer fault test |
| WLL-ANI-004 | Animal Care/Continuity | H-008 | R | Private care coverage plan |
| WLL-SEC-001 | Security | H-007 | T | External exposure scan |
| WLL-SEC-002 | Identity/Access | H-007 | T | Role and credential test |
| WLL-SEC-003 | Remote Access | H-007 | I/R | Configuration and approval record |
| WLL-SEC-004 | Backup/Data | H-006,H-007 | T | Restore drill |
| WLL-SEC-005 | Network Security | H-007,H-016,H-023 | A/T | Trust-zone architecture, segmentation and revocation tests |
| WLL-PRV-001 | Data Governance | H-007 | R | Data inventory |
| WLL-PRV-002 | Privacy/Network | H-007 | T/R | Traffic inspection |
| WLL-PRV-003 | UX/Privacy | H-007 | R/D | Resident privacy review |
| WLL-PRV-004 | Repository Governance | H-007 | I | Publication checklist |
| WLL-AI-001 | Local AI | H-006,H-010 | T | AI service-stop test |
| WLL-AI-002 | AI Governance | H-010 | R/A | Architecture policy review |
| WLL-AI-003 | AI UX/Controls | H-010 | T | Confirmation workflow test |
| WLL-AI-004 | Local AI/Privacy | H-007 | T | Network egress test |
| WLL-FAM-001 | Family Experience | TBD | R | Family principles review |
| WLL-FAM-002 | Family Experience | TBD | R | Stakeholder design review |
| WLL-FAM-003 | Family Experience | TBD | R | Space/routine design review |
| WLL-ACC-001 | Accessibility | H-005 | P/R | Accessibility review |
| WLL-FAM-004 | Education | TBD | R/D | Optional learning prototype review |
| WLL-MNT-001 | Maintenance | H-001,H-002,H-003,H-005,H-009 | I/R | Asset register audit |
| WLL-MNT-002 | Maintenance | H-002,H-009 | R | Spares and service readiness |
| WLL-MNT-003 | Economics | TBD | A | Lifecycle cost model |
| WLL-MNT-004 | Procurement | H-006,H-007 | R | Repairability/options appraisal |
| WLL-MNT-005 | Operations | H-001 to H-009 | D | Periodic drill record |

| WLL-NFR-001 | All critical domains | H-001 to H-009 | A/R | Approved availability and recovery target schedule |
| WLL-NFR-002 | Alerts/Continuity | H-002,H-003,H-005,H-009 | T | Alarm timing and escalation test records |
| WLL-NFR-003 | Smart Home | H-006 | T | Cloud-disconnection test |
| WLL-NFR-004 | UX/Operations | H-008,H-010 | D | Caregiver usability report |
| WLL-NFR-005 | Documentation/Operations | H-006,H-008 | D/R | Independent maintainer handover exercise |
| WLL-NFR-006 | Data Governance | H-007 | R/T | Retention and deletion audit |
| WLL-NFR-007 | Architecture/Procurement | H-006,H-007 | R | Interface and portability review |
| WLL-NFR-008 | Safety Assurance | H-001,H-002,H-004,H-005 | R/P | Independent evidence and professional review |
| WLL-NFR-009 | Economics/Resource Systems | TBD | A/R | Lifecycle cost and resource model |
| WLL-NFR-010 | UX/Accessibility | H-005 | T | Accessibility and non-color status test |
| INT-001 | Utility Interfaces | H-001,H-005 | P/R | Utility interface compliance review |
| INT-002 | Plumbing | H-004 | P/I | Backflow and cross-connection inspection |
| INT-003 | Remote Alerts/Privacy | H-007 | T/R | Approved data-flow and egress test |
| INT-004 | Identity/Service Access | H-007 | T | Time-bounded access and revocation test |
| INT-005 | Architecture Governance | H-006,H-007 | R | C0/C1 cloud dependency review |

| WLL-CONT-010 | Continuity | H-008,H-022 | R/D | Founder and adult-absence tabletop exercise |
| WLL-CONT-011 | Child-care continuity | H-008 | R | Private legal/care handover review |
| WLL-CONT-012 | Caregiver operations | H-008,H-022 | R/D | Coverage roster and accepted-handover drill |
| WLL-CONT-013 | All C0/C1 services | H-001 to H-024 | A/D | Minimum-service and interruption schedule |
| WLL-CONT-014 | Continuity dependencies | H-008,H-016,H-022,H-024 | A | Dependency and single-point-of-failure review |
| WLL-RES-009 | Safety engineering | H-001 to H-024 | R | FMEA review and action register |
| WLL-RES-010 | Verification | H-001 to H-024 | R | Approved safe test plans |
| WLL-RES-011 | Risk governance | H-001 to H-024 | R | Severity override and risk acceptance record |
| WLL-RES-012 | Resilience architecture | H-001 to H-024 | A | Common-cause dependency analysis |
| WLL-ENE-007 | Energy | H-011,H-014,H-015 | A/R | Measured load inventory |
| WLL-ENE-008 | Energy | H-012,H-013,H-015 | A | Seasonal battery/PV model |
| WLL-ENE-009 | Electrical | H-001,H-011,H-012,H-013 | P | Licensed design and commissioning evidence |
| WLL-ENE-010 | Energy controls | H-005,H-011,H-014,H-015 | T | Load-shed and recovery test report |

## Verification status
All requirements: NOT VERIFIED (no physical system exists).
Design evidence: initial documentation only.
Open traceability gaps: formal hazard IDs for family/privacy/economic requirements; detailed interface requirements; site-specific codes; quantified acceptance criteria; test procedure IDs; evidence repository conventions.

## Change rule
When a requirement changes, update this matrix in the same change set. When a new hazard is added, assess all linked requirements. When a test fails, open a defect and keep the requirement unverified until retest passes.


## Supplementary continuity evidence mapping (2026-12-31)

The following artifacts extend, but do not replace, the primary evidence references above:

| Requirement family | Supplementary evidence | Current status |
|---|---|---|
| WLL-CONT-001..014 | `engineering/failure-analysis/combined-outage-response-matrix.md`; `engineering/failure-analysis/failure-drill-plan.md` DR-007, DR-008, DR-012, DR-017, DR-022, DR-023 | Proposed; tabletop/drill execution pending |
| WLL-RES-001..012 | Combined outage response matrix OR-001..OR-016; common-cause scenarios CC-S01..CC-S15 | Analysis drafted; safe tests and professional review pending |
| WLL-HOM-001..008 | DR-001, DR-002, DR-015, DR-016, DR-018; architecture acceptance checks | Software CI does not verify physical controller independence |
| WLL-ENE-001..010 | DR-006, DR-013, DR-014; OR-001..OR-004 | Site load data and qualified electrical review pending |
| WLL-WAT-001..007 | DR-019; OR-009 | Site plumbing design, water-quality evidence and professional inspection pending |
| WLL-CLM-001..005 | DR-021; OR-004, OR-011 | Site sensors, calibrated data and HVAC/building-services review pending |
| WLL-AQU-001..004 | DR-009, DR-020; OR-010 | Empty-rig tests only; no live-animal test or stocking approval |
| WLL-ANI-001..004 | DR-010, DR-022, DR-023; OR-012, OR-013 | Private care roster, welfare review and human handover evidence pending |
| WLL-SEC-001..005 | DR-005, DR-024, DR-025; OR-006, OR-014, OR-016 | Isolated security/restore testing pending |
| WLL-MNT-001..005 | DR-005, DR-011, DR-024; recovery gate in combined matrix | Asset register, service contracts and restore drill pending |

No requirement becomes VERIFIED through the addition of a planned test case. Verification status remains NOT VERIFIED until the relevant test is executed and evidence reviewed.


## Supplementary energy and care-capacity evidence mapping (2026-12-31)

| Requirement family | New evidence | Status / limitation |
|---|---|---|
| WLL-ENE-001..010 | `tools/energy_resilience_simulator.py`; `tools/data/energy-resilience-sample.csv`; `engineering/energy/energy-resilience-simulator-method.md` | Software screening only; synthetic data; site load, battery/inverter data and professional review pending |
| WLL-CONT-001..014 | `tools/care_coverage_simulator.py`; `tools/data/role-capacity-sample.csv`; `engineering/continuity/continuity-capacity-and-cost-model.md`; `operations/absence-coverage-scenarios.md` | Shared weekly role capacity modeled with synthetic values; actual guardian, caregiver and provider availability unconfirmed; scheduling/overnight/leave/fatigue validation pending |
| WLL-MNT-001..005 | `engineering/maintenance/asset-lifecycle-and-spares-template.md`; `docs/13-maintenance/maintenance-economics.md` | Template only; no selected asset, service contract or spare stock |
| WLL-NFR-009 | Energy/care model outputs and lifecycle template | Illustrative cost/energy screening; measured data and actual quotes pending |

All linked requirements remain NOT VERIFIED. Passing software tests verify code paths only, not physical systems, human availability, legal arrangements or safety.


## SRS-001 v0.4.0 supplementary traceability

| Requirement ID | Design domain | Verification | Evidence artifact | Status / limitation |
|---|---|---|---|---|
| WLL-CONT-015 | Human continuity | A/T/R | tools/care_schedule_validator.py; time-window care coverage validation; private accepted roster | Software checks synthetic time windows only; real people, legal eligibility, safeguarding, rest and availability are unverified |
| WLL-ENE-011 | Energy data governance | T/R | tools/energy_data_quality.py; real-site data capture and quality protocol | Synthetic fixture passes schema checks; no measured site data or meter calibration evidence |
| WLL-MNT-006 | Lifecycle economics | A/R | tools/lifecycle_cost_simulator.py; lifecycle cost method; operating cost budget template | Synthetic sample only; real quotations, tariffs, replacement data and owner-approved budget are absent |

All three requirements remain NOT VERIFIED. Passing CI verifies software behavior, not real-world source quality, care availability, legal status, affordability or safety.

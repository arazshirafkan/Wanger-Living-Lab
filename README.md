# Wanger Living Lab

**A long-term, privacy-first, resilient home and sustainable-living engineering project.**

> A home must protect the life inside it, not depend on the person who built it.

Wanger Living Lab explores the design, simulation, documentation and eventual construction of a family home that is safe, maintainable, resource-aware and able to continue essential operations when an owner is absent, the internet is unavailable, or individual systems fail.

## Project status

**Stage:** Documentation and feasibility foundation. No site has been selected; no construction, hardware procurement, paid infrastructure, DNS changes or external deployment are authorized by this repository.

All technical choices are provisional until supported by requirements, research, testing and explicit approval.

## Guiding principles

- **People first:** the home serves its residents; technology never becomes the purpose.
- **Founder independence:** no essential function depends on one person's knowledge or presence.
- **Human care remains essential:** automation supports, but never replaces, guardianship, childcare, animal welfare, clinical care or competent human supervision.
- **Local-first and offline-capable:** core functions should continue without cloud access or internet connectivity.
- **Fail-safe by design:** failures move systems toward safe, understandable states.
- **Manual control:** residents and trained caregivers can override automation.
- **Privacy by default:** minimize collection, retention and external disclosure of household data.
- **Maintainability:** use documented, repairable systems and avoid unnecessary complexity.
- **Evidence before claims:** distinguish ideas, proposals, verified facts and tested implementations.
- **Cost-aware sustainability:** optimize lifecycle cost, resilience and environmental impact, not showroom specifications.
- **Family autonomy:** participation in projects and chores is age-appropriate and never forced as a condition of belonging.

## Scope

The project may eventually cover smart-home control, local computing and AI, energy, water, climate, greenhouses, aquaponics, animal care, food production, safety, maintenance, family experience and education. This repository records requirements and engineering decisions; it is not a substitute for licensed design, code compliance, veterinary advice or professional safety review.

## Documentation map

- [Vision](VISION.md), [Project Charter](PROJECT_CHARTER.md), [Roadmap](ROADMAP.md), [Changelog](CHANGELOG.md).
- [Architecture Decision Records](decisions/).
- [System concepts and domain documents](docs/).
- [System Requirements Specification (SRS-001)](engineering/requirements/SRS-001-system-requirements-specification.md).
- [Requirements Traceability Matrix (RTM)](engineering/requirements/requirements-traceability-matrix.md).
- [Verification and Validation Plan](engineering/verification/verification-and-validation-plan.md).
- [Open Decisions and Assumptions](engineering/requirements/open-decisions-and-assumptions.md).
- [Common-cause dependency analysis](engineering/architecture/common-cause-dependency-analysis.md).
- [Combined outage and continuity response matrix](engineering/failure-analysis/combined-outage-response-matrix.md).
- [Failure drill plan](engineering/failure-analysis/failure-drill-plan.md) and [initial FMEA](engineering/failure-analysis/FMEA-001-initial-failure-mode-and-effects-analysis.md).
- [Family and caregiver operations handbook](operations/family-and-caregiver-handbook.md).
- [Engineering tools](tools/README.md), including the [energy resilience simulator](tools/energy_resilience_simulator.py), [care/maintenance coverage simulator](tools/care_coverage_simulator.py), and synthetic sample data.
- [Energy resilience simulator method](engineering/energy/energy-resilience-simulator-method.md).
- [Continuity capacity and cost model](engineering/continuity/continuity-capacity-and-cost-model.md), [time-window care validator](tools/care_schedule_validator.py), [time-window validation method](engineering/continuity/time-window-care-coverage-validation.md), [continuity readiness gate](engineering/continuity/continuity-readiness-gate.md), and [six-month absence scenarios](operations/absence-coverage-scenarios.md).
- [Energy data quality checker](tools/energy_data_quality.py) and [real-site measurement protocol](engineering/energy/real-site-data-capture-and-quality.md).
- [Lifecycle cost simulator](tools/lifecycle_cost_simulator.py), [cost model method](engineering/maintenance/lifecycle-cost-model-method.md), [operating-cost budget template](engineering/maintenance/operating-cost-budget-template.md), and [asset lifecycle/spares template](engineering/maintenance/asset-lifecycle-and-spares-template.md).
- [Water balance model](tools/water-model-README.md) and [sample data](tools/data/water-sample.csv).
- [House/greenhouse climate model](tools/climate-model-README.md) and [sample data](tools/data/climate-sample.csv).
- [Integrated digital architecture](engineering/architecture/integrated-digital-architecture.md).
- [Hazard register](engineering/failure-analysis/initial-hazard-register.md) and [FMEA-001](engineering/failure-analysis/FMEA-001-initial-failure-mode-and-effects-analysis.md).
- [Failure drill plan](engineering/failure-analysis/failure-drill-plan.md).
- [Continuity architecture and absence scenarios](docs/02-continuity-system/continuity-architecture-and-scenarios.md).
- [Energy resilience architecture](docs/05-energy/energy-resilience-architecture.md), [load inventory template](engineering/energy/load-inventory-template.md) and [energy sizing method](engineering/energy/energy-sizing-workbook-method.md).
- [Operations and continuity](operations/), including the [family and caregiver handbook](operations/family-and-caregiver-handbook.md).
- [Research register](research/).
- [Simulation workspace](simulations/) and [energy simulator](tools/README.md).

## Document maturity labels

- `DRAFT`: working text, not approved.
- `PROPOSED`: coherent proposal awaiting review.
- `APPROVED`: explicitly accepted project decision.
- `IMPLEMENTED`: built and verified in a stated environment.
- `DEPRECATED`: superseded; retained for history.
- `BLOCKED`: cannot progress until a dependency is resolved.

A document's maturity is not proof of regulatory compliance or real-world safety.

## Non-goals and safety boundaries

This project does not assume that children or animals can be left without responsible human care for extended periods. A continuity plan must identify trusted adults, legal guardianship arrangements where applicable, backup caregivers, emergency contacts and professional services. No automated system can assume parental responsibility.

Life-safety systems, electrical installations, potable-water systems, structural design, fire protection, animal facilities and food production require jurisdiction-specific professional review before implementation.

## Working agreement

1. Record significant decisions and their rationale in an ADR.
2. Link requirements to designs, hazards, tests and evidence.
3. Never describe an untested concept as operational.
4. Preserve history; supersede rather than silently erase important decisions.
5. Keep private family, medical, location, access and security information out of this public repository.
6. No paid service, hardware purchase, server deployment or DNS change without explicit written owner approval.
7. Prefer small, reviewable commits and clear change notes.
8. Update the SRS and RTM together whenever requirements change.

## Current next step

Review the SRS, FMEA, water/climate/energy resilience models, care coverage assumptions, integrated digital architecture, common-cause dependency analysis, continuity scenarios and caregiver handbook with the co-owner and qualified professionals. Replace synthetic inputs with sourced or measured local data. Confirm role capacity privately, obtain jurisdiction-specific guardianship advice, and close model limitations before using outputs for decisions. Do not select hardware or begin construction before the requirements and safety gates are satisfied.

---
**Repository:** `arazshirafkan/Wanger-Living-Lab`  
**Status:** Foundation / research / documentation  
**Language:** English-first technical source; Persian companion documentation may be added as the project matures.

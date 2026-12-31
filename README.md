# Wanger Living Lab

**A long-term, privacy-first, resilient home and sustainable-living engineering project.**

> A home must protect the life inside it, not depend on the person who built it.

Wanger Living Lab explores the design, simulation, documentation and eventual construction of a family home that is safe, maintainable, resource-aware and able to continue essential operations when an owner is absent, the internet is unavailable, or individual systems fail.

## Project status

**Current status: ON HOLD — SITE ACQUISITION.** The documentation and software foundation is sufficiently established for a controlled pause. Active feature expansion and site-specific design are deferred until a property is selected and the owner explicitly reactivates the project.

This is not construction readiness or real-world safety validation. No site has been selected; no construction, hardware procurement, paid infrastructure, DNS changes or external deployment are authorized.

See [Project Holding State and Reactivation Gate](PROJECT_HOLD_AND_REACTIVATION.md) for the formal scope, deferred work and conditions for resuming.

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
- [Project Holding State and Reactivation Gate](PROJECT_HOLD_AND_REACTIVATION.md).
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
- [Engineering tools](tools/README.md), including energy, care, water, climate, data-quality and lifecycle-cost screening tools.
- [Operations and continuity](operations/), [research register](research/) and [simulation workspace](simulations/).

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

**No active project work is scheduled before property selection.** Keep the repository in maintenance-only mode: correct defects, preserve reproducible validation, and record only material research or decisions. Once a property is selected, obtain owner approval to reactivate and follow the [reactivation gate](PROJECT_HOLD_AND_REACTIVATION.md). Site-specific design, purchases and construction remain separate approval stages.

---
**Repository:** `arazshirafkan/Wanger-Living-Lab`  
**Status:** ON HOLD — SITE ACQUISITION  
**Language:** English-first technical source; Persian companion documentation may be added as the project matures.

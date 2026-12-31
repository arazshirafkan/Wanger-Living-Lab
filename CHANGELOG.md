# Changelog

## 2026-12-31 — Energy resilience, care coverage and lifecycle planning
- Added a chronological energy resilience screening simulator with critical-load-first service, flexible load shedding, battery reserve, PV charging and a 12-case battery/PV sensitivity sweep.
- Added synthetic energy outage sample data and a method/limitations document; no site-specific autonomy or equipment sizing is claimed.
- Added a privacy-safe weekly care and maintenance coverage simulator for one-parent and both-parents-absent scenarios, with guardian-required task safeguards, shared weekly role capacity across tasks and a 26-week cost proxy. A scenario-specific role-capacity CSV was added; actual availability and legal status remain unconfirmed.
- Added abstract role-only sample data, six-month absence tabletop scenarios, and an asset lifecycle/spares template.
- Expanded CI to compile and self-test both tools and execute both sample workflows.
- Updated README, roadmap, VVP, RTM and maintenance economics documentation. All inputs are synthetic; shared-person scheduling, real provider availability, legal guardianship, measured site data and professional validation remain open.
- No hardware purchase, paid service, deployment, DNS change or construction authorization.

## 2026-12-31 — Water, climate and integrated digital architecture
- Added a water balance simulator with first-flush, tank storage/overflow, non-potable demand and strict potable/aquaponics stream separation.
- Added a house/greenhouse climate screening simulator with separate zone runs, thermal balance, humidity, dehumidification and condensation-risk indicators.
- Added a technology-neutral local-first digital architecture, trust zones, data classification, recovery design and initial threat model.
- Updated SRS-001 to v0.3.0 and added seven requirements; updated RTM, open decisions, VVP, README and Stage 2 roadmap.
- Synthetic examples and model self-tests are engineering aids only; physical performance, water quality, regulatory compliance and equipment sizing remain unverified.
- No technology selected, no hardware purchased, no paid services or deployment authorized.

# Changelog

## 2026-12-31 — Dependency analysis, energy simulator and caregiver handbook
- Executed simulator syntax compilation, self-tests (outage discharge, grid import, PV charging during outage, negative-energy, invalid critical-load and grid-flag inputs) and synthetic winter/summer CLI run; all final checks passed. Synthetic example showed zero unmet critical energy in both groups but is not site evidence.
- Added a common-cause dependency map and 14 shared-dependency failure themes linked to the existing hazard register and FMEA.
- Added a plain-language family/caregiver operations handbook template with handover acceptance, failure cards, outage guidance and private-data boundaries.
- Added a dependency-free Python energy screening simulator, CSV input contract, synthetic winter/summer demonstration data and run instructions.
- Added simulator self-tests and explicit limitations; no equipment sizing, electrical design or safety verification is claimed.
- Updated README, roadmap and RTM to link new artifacts and map existing requirements to evidence.
- All content remains proposed; no site data, hardware purchase, deployment or installation is authorized.

# Changelog

## 2026-12-31 — FMEA, continuity and energy architecture
- Added FMEA-001 with 24 preliminary failure modes, S/O/D scoring, RPN caveats and risk-acceptance rules.
- Added continuity architecture covering founder absence, one-adult unavailability and simultaneous unavailability of both usual adults, with explicit human-care boundaries.
- Added energy resilience architecture, load inventory template and sizing workbook method.
- Added controlled failure-drill plan and expanded hazard register to 24 linked hazard IDs.
- Updated SRS to v0.2.0 and added continuity, risk engineering and energy requirements; updated RTM.
- Linked the detailed continuity and energy architectures from the concise domain overview documents.
- Updated roadmap to distinguish completed documentation from remaining owner, professional and site-specific validation.
- No hardware selected, no equipment sized, no purchase or installation authorized; all risk ratings remain preliminary.

Dates use YYYY-MM-DD.

## 2026-12-31 — Requirements engineering baseline
- Added SRS-001 with system, functional, non-functional, interface, safety, privacy and continuity requirements.
- Added requirements traceability matrix linking requirements to domains, hazards and verification evidence.
- Added Verification and Validation Plan with test levels, failure scenarios and acceptance rules.
- Added open decisions, assumptions and constraints register.
- Marked the original initial requirements file as superseded while preserving its history.
- Updated README documentation map and change-control expectations.
- All requirements remain proposed/draft and unverified; no physical implementation or procurement is authorized.

## 2026-12-31 — Initial documentation foundation
- Initialized repository and project README.
- Added project charter, vision, roadmap, architecture principles and initial ADRs.
- Added requirements, continuity, safety, privacy, energy, water, greenhouse, aquaponics, animal-care, operations and research documents.
- All engineering concepts are proposals; no physical implementation is represented as complete.


## 2026-12-31 — Validation and continuity engineering

- Added GitHub Actions Python validation workflow; latest run `52968110519` completed successfully with compile, energy/water/climate self-tests and sample CLI runs.
- Expanded FMEA-001 with 12 role-owned action records and evidence-based closure rules; no risks are closed.
- Expanded common-cause analysis with 15 combined dependency scenarios and an independence checklist.
- Expanded failure drill plan with DR-013..DR-025, explicit pass/fail/blocked rules and safe test boundaries.
- Added combined outage and continuity response matrix covering 16 outage combinations, human handover states and recovery gates.
- Updated README, VVP and roadmap references. All new operational controls remain proposed pending site-specific review and evidence.

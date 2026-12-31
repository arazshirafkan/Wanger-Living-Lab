# SRS-001 — System Requirements Specification
Status: DRAFT · Version: 0.4.0 · Baseline date: 2026-12-31 · updated with energy data provenance, time-window care and lifecycle cost controls
Owner approval: PENDING
Applies to: Wanger Living Lab, future site-specific family property

## 1. Purpose
Define the system-level requirements and verification approach for a resilient, maintainable, privacy-preserving family home and productive landscape. This is a requirements baseline, not a construction specification, safety certificate or authorization to buy equipment.

## 2. System vision and outcomes
The system shall support safe, comfortable family life; remain operable during founder absence; provide understandable modes for residents and trained caregivers; use energy and water responsibly; support optional food production and animal habitats only where welfare and feasibility are demonstrated; and preserve privacy and autonomy.

## 3. Scope and system boundary
Included: building-integrated controls; local computing; energy monitoring and backup concepts; water management; climate and ventilation monitoring; greenhouse systems; optional aquaponics and animal habitats; security and privacy; human operations; continuity; maintenance; family experience; simulations and verification.
Excluded from this baseline: detailed architectural/structural design; electrical single-line diagrams; final battery sizing; plumbing schematics; species selection; clinical systems; legal guardianship decisions; construction procurement; installation; certification; and any claim of off-grid autonomy.

## 4. Stakeholders and roles
- Residents: people living in the home; retain understandable manual control and privacy rights.
- Owner/project sponsor: approves scope, budget, risk acceptance and deployment.
- Co-owner/partner: equal stakeholder in home experience, privacy, accessibility and operating decisions.
- Children: age-appropriate autonomy and privacy; no compulsory participation in optional projects.
- Primary and backup caregivers: trained humans responsible for agreed care and routine procedures during absence.
- Licensed professionals: design, inspect and certify regulated systems within their competence.
- Service providers and veterinarians: specialist maintenance and animal health support.
- Emergency services and utilities: external response and infrastructure dependencies.

## 5. Operating environments and modes
NORMAL; OWNER-AWAY; CAREGIVER; EMERGENCY; MAINTENANCE; RECOVERY. Mode transitions shall be documented, visible to authorized users and reversible only when safe. Exact role permissions and alert routes remain to be specified.

## 6. Criticality classes
C0 — life safety / prevention of serious harm.
C1 — essential continuity / major property or animal-welfare consequence.
C2 — important comfort and household function.
C3 — convenience, enrichment or optimization.
Final classification is per function and requires hazard review. A feature may have different criticality depending on context.

## 7. Requirement conventions
"Shall" indicates a mandatory requirement in this proposed baseline. "Should" indicates a preferred design objective. "May" indicates an optional capability. Each requirement has a stable ID, priority and verification method. TBD means evidence or a decision is still required; it is not permission to guess.

Verification methods: INSPECTION (I), ANALYSIS (A), DEMONSTRATION (D), TEST (T), DOCUMENT REVIEW (R), PROFESSIONAL CERTIFICATION/APPROVAL (P).

Priority: MUST, SHOULD, COULD. Safety and legal obligations supersede convenience priorities.

## 8. Functional requirements

### 8.1 Continuity and human operation
- WLL-CONT-001 [MUST, C0]: Essential household functions shall not require the founder's physical presence, personal memory or personal account. Verify by caregiver scenario demonstration.
- WLL-CONT-002 [MUST, C0]: The continuity plan shall separately cover founder absence, absence of one usual adult, and simultaneous absence of all usual adults. Verify by document review and tabletop exercise.
- WLL-CONT-003 [MUST, C0]: Children shall have a named, trusted and legally appropriate human care arrangement for periods when usual parents/guardians cannot provide care. Automation shall not be represented as a substitute. Verify by private plan review; do not store names or private details in this public repository.
- WLL-CONT-004 [MUST, C1]: Each critical subsystem shall have a plain-language operating procedure, safe shutdown procedure, escalation contact role and recovery checklist. Verify by document review and caregiver demonstration.
- WLL-CONT-005 [MUST, C1]: Each critical process shall have a primary and backup trained human role where practical; unstaffed processes shall have a documented external service response. Verify by roster review and drill.
- WLL-CONT-006 [MUST, C1]: Caregiver mode shall expose only the controls and information required for the caregiver's assigned duties. Verify by access-control test.
- WLL-CONT-007 [SHOULD, C2]: The home should provide a concise daily/weekly status summary that distinguishes confirmed faults from advisory observations. Verify by demonstration.
- WLL-CONT-008 [MUST, C1]: Operating instructions shall be available locally without internet and in a printed emergency pack. Verify by offline inspection.
- WLL-CONT-009 [MUST, C1]: Critical procedures shall be understandable by a trained non-specialist and shall clearly identify tasks that must be escalated to a licensed professional. Verify by usability test.

- WLL-CONT-010 [MUST, C0]: The continuity plan shall define separate response paths for founder-only absence, absence of either usual adult, and simultaneous unavailability of all usual adults. Verify by tabletop exercise.
- WLL-CONT-011 [MUST, C0]: Every child-care continuity scenario shall identify a legally appropriate responsible adult, a backup adult, a handover method and an escalation path; private identities shall remain outside this public repository. Verify by private plan review.
- WLL-CONT-012 [MUST, C1]: Caregiver coverage shall include routine, overnight, weekend, holiday, illness and transport contingencies as applicable; an unconfirmed notification shall never count as accepted care. Verify by roster audit and drill.
- WLL-CONT-013 [MUST, C1]: Each C0/C1 service shall have a defined minimum viable operating mode, maximum tolerable interruption and human fallback. Verify by continuity analysis and drill.
- WLL-CONT-014 [MUST, C1]: Household continuity shall not depend on a single caregiver, a single phone, a single cloud identity or one undocumented procedure. Verify by dependency review.
- WLL-CONT-015 [MUST, C1]: Time-overlapping care and operational duties shall not be assigned to the same human resource beyond that resource's confirmed availability; guardian-required duties shall be covered only by an eligible responsible adult. Verify by time-window roster analysis and private handover review.

### 8.2 Resilience and degraded operation
- WLL-RES-001 [MUST, C0]: Every C0/C1 function shall define a safe state for loss of mains power, controller, network, sensor input and external service as applicable. Verify by hazard analysis and failure tests.
- WLL-RES-002 [MUST, C1]: No general-purpose central server, internet connection, cloud account or AI model shall be the sole control path for a C0 function. Verify by architecture inspection and failure test.
- WLL-RES-003 [MUST, C1]: Critical equipment shall retain a safe manual control or isolation method accessible to an authorized person. Verify by physical inspection and demonstration.
- WLL-RES-004 [MUST, C1]: The design shall identify single points of failure and either eliminate them, provide independent redundancy or document an accepted human fallback. Verify by FMEA and architecture review.
- WLL-RES-005 [MUST, C1]: Recovery procedures shall verify physical safety and system state before automation resumes after a fault. Verify by recovery drill.
- WLL-RES-006 [SHOULD, C2]: Nonessential features should degrade before essential services when energy or compute resources are constrained. Verify by load-shed test.
- WLL-RES-007 [MUST, C1]: Critical alarms shall have a defined recipient, response expectation, acknowledgement and escalation path; an unacknowledged remote notification shall not be treated as resolved. Verify by alarm test.
- WLL-RES-008 [MUST, C1]: Backup power autonomy targets shall be derived from load analysis, hazard consequence, local outage history and realistic human response times. Verify by engineering analysis and commissioning test.

- WLL-RES-009 [MUST, C1]: The project shall maintain an FMEA with severity, occurrence, detectability, existing controls, recommended actions, owner and residual risk for each significant failure mode. Verify by review.
- WLL-RES-010 [MUST, C1]: C0/C1 failure tests shall use a safe isolated test environment or approved professional commissioning method; tests shall not deliberately expose residents, animals or property to hazardous failure. Verify by test-plan review.
- WLL-RES-011 [MUST, C1]: Risk acceptance shall not rely on RPN alone; any credible severe-harm scenario requires explicit safety review regardless of numerical score. Verify by risk review.
- WLL-RES-012 [MUST, C1]: Critical functions shall be analyzed for common-cause failures and shared dependencies, including power, network, location, water source, communications and caregiver availability. Verify by dependency analysis.

### 8.3 Smart-home and control platform
- WLL-HOM-001 [MUST, C1]: Core local controls shall remain available during loss of internet connectivity. Verify by network isolation test.
- WLL-HOM-002 [MUST, C1]: A loss or restart of the automation platform shall not disable independent protective devices or equipment-level safety interlocks. Verify by fault injection.
- WLL-HOM-003 [MUST, C1]: Critical controls shall not depend solely on voice, mobile applications or a cloud service. Verify by inspection and usability test.
- WLL-HOM-004 [SHOULD, C2]: The resident interface should present clear system state, alert severity, recommended safe action and last update time. Verify by usability test.
- WLL-HOM-005 [MUST, C1]: The system shall record material configuration changes with actor, timestamp and change summary, subject to privacy and retention policy. Verify by audit-log test.
- WLL-HOM-006 [MUST, C1]: Device and platform selection shall consider support lifecycle, update provenance, interoperability, offline behavior, repairability and replacement options. Verify by procurement evaluation record.
- WLL-HOM-007 [MUST, C1]: Each C1 domain controller shall retain its defined local fallback when the integration bus, central server, internet or cloud identity is unavailable. Verify by isolated fault testing.
- WLL-HOM-008 [MUST, C1]: Loss, staleness or implausibility of sensor telemetry shall be surfaced as UNKNOWN/STALE/FAULT and shall not be represented as a safe or normal condition. Verify by sensor and data-path fault tests.

### 8.4 Energy
- WLL-ENE-001 [MUST, C1]: All known household loads shall be inventoried and assigned a criticality tier before energy storage or generation is sized. Verify by reviewed load schedule.
- WLL-ENE-002 [MUST, C1]: Energy design shall distinguish life-safety, critical continuity, essential comfort and deferrable loads. Verify by design review.
- WLL-ENE-003 [MUST, C0]: Electrical protection, earthing, isolation, battery safety and grid interaction shall comply with applicable local regulations and be designed/reviewed by qualified professionals. Verify by professional approval.
- WLL-ENE-004 [MUST, C1]: The system shall expose a safe and documented response to grid outage, low battery, inverter fault and generator unavailability where a generator is included. Verify by analysis and commissioning test.
- WLL-ENE-005 [SHOULD, C2]: Energy monitoring should report consumption and generation by useful categories and time period without collecting unnecessary personal behavior data. Verify by data review.
- WLL-ENE-006 [MUST, C1]: No design shall assume a stated autonomy duration until load profiles, seasonal generation, usable storage, conversion losses and reserve margins are analyzed. Verify by calculation review.

- WLL-ENE-007 [MUST, C1]: Energy sizing shall use a documented load inventory with measured consumption, duty cycle, startup surge, seasonal use and approved criticality tier. Verify by reviewed load schedule.
- WLL-ENE-008 [MUST, C1]: Battery and PV sizing shall include seasonal scenarios, conversion losses, battery aging, temperature effects, reserve and low-generation periods. Verify by reproducible analysis.
- WLL-ENE-009 [MUST, C0]: Grid interaction, islanding, transfer switching, battery protection, earthing and electrical installation shall be designed and commissioned by qualified professionals under applicable local rules. Verify by professional approval.
- WLL-ENE-010 [MUST, C1]: Critical and deferrable loads shall have a documented, tested load-shed sequence and safe recovery behavior. Verify by controlled commissioning test.
- WLL-ENE-011 [MUST, C1]: Energy-model input datasets shall record timestamp, timezone, interval duration, units, source provenance and evidence class; duplicate, unordered or inconsistent intervals shall be flagged before model use. Verify by automated data-quality checks and independent source review.

### 8.5 Water and plumbing
- WLL-WAT-001 [MUST, C0]: Potable water shall be physically protected from cross-connection with rainwater, irrigation, aquaponics and wastewater systems. Verify by professional plumbing review and inspection.
- WLL-WAT-002 [MUST, C1]: Every stored non-potable water source shall be identified, access-controlled and labeled at points of use. Verify by inspection.
- WLL-WAT-003 [MUST, C1]: Leak and overflow scenarios shall have documented detection, isolation, drainage and human response measures. Verify by controlled test.
- WLL-WAT-004 [SHOULD, C2]: Water monitoring should quantify major uses and identify abnormal flow patterns while respecting privacy. Verify by demonstration.
- WLL-WAT-005 [MUST, C1]: Water reuse and treatment shall be designed for the intended end use and applicable local law; sensor readings alone shall not certify drinking-water safety. Verify by laboratory evidence and professional review where required.
- WLL-WAT-006 [MUST, C1]: Rainwater feasibility shall be assessed with a traceable time-series water balance including catchment area, rainfall, runoff losses, first-flush diversion, storage capacity, demand and overflow. Verify by reproducible model review using local climate and measured demand data.
- WLL-WAT-007 [MUST, C0]: Water-flow models and control interfaces shall explicitly preserve potable, non-potable, wastewater and aquaponics process-water boundaries; no model output or software command may imply potable safety or authorize cross-connection. Verify by interface review and professional plumbing assessment.

### 8.6 Climate and greenhouse
- WLL-CLM-001 [MUST, C1]: Occupied spaces shall have professionally designed ventilation and temperature control appropriate to local climate and applicable requirements. Verify by professional design review and commissioning.
- WLL-CLM-002 [MUST, C1]: Loss of a climate sensor or actuator shall be detectable where it could create a hazardous condition. Verify by fault test.
- WLL-CLM-003 [SHOULD, C2]: Passive design, shading, insulation and natural ventilation should be evaluated before adding complex active control. Verify by energy/building analysis.
- WLL-CLM-004 [MUST, C1]: House and greenhouse climate feasibility shall be modeled as separate zones with documented thermal, ventilation, solar and moisture assumptions and seasonal boundary conditions. Verify by reproducible analysis and independent review.
- WLL-CLM-005 [MUST, C1]: Climate analysis shall identify potential overheating, under-temperature, excessive humidity and condensation conditions, while explicitly stating model limitations and required physical measurements. Verify by model review and sensor-data comparison before design use.
- WLL-GRN-001 [MUST, C1]: Greenhouse control shall define safe responses to overheating, freezing, ventilation failure, irrigation failure and power loss. Verify by hazard review and test.
- WLL-GRN-002 [MUST, C2]: Plant selection and production targets shall be based on local climate, available light, water, labor and growing season. Verify by horticultural plan review.
- WLL-GRN-003 [MUST, C1]: Animal spaces shall not be placed in a greenhouse solely for convenience; species-specific welfare, air quality, thermal, hygiene and biosecurity requirements must be assessed. Verify by expert review.

### 8.7 Aquaponics and animal welfare
- WLL-AQU-001 [MUST, C0]: No aquatic animals shall be stocked until water chemistry, stocking density, filtration, aeration, temperature, quarantine and emergency response have been reviewed by competent aquaculture expertise. Verify by signed readiness review.
- WLL-AQU-002 [MUST, C0]: Critical aquatic life-support shall have a tested response to power, pump, aeration and sensor failure. Verify by controlled non-harmful failure tests before stocking.
- WLL-AQU-003 [MUST, C1]: Water-quality monitoring shall be supported by calibrated instruments and suitable manual test methods. Verify by calibration and cross-check records.
- WLL-AQU-004 [MUST, C1]: Aquaponics water shall remain separate from potable water and food-contact surfaces unless an approved, compliant treatment design explicitly permits a defined interface. Verify by professional review.
- WLL-ANI-001 [MUST, C0]: Each animal species shall have a documented welfare plan covering space, social needs, enrichment, diet, climate, hygiene, veterinary care, legal status and lifespan before acquisition. Verify by expert review.
- WLL-ANI-002 [MUST, C0]: Automation shall not be the sole means of daily animal observation, feeding assurance, welfare assessment or emergency response. Verify by operating-plan review and caregiver drill.
- WLL-ANI-003 [MUST, C1]: Automated feeders and waterers shall detect or make discoverable low supply, blockage or abnormal operation and shall have a human inspection routine. Verify by fault-injection test.
- WLL-ANI-004 [MUST, C1]: Animal care shall have named primary and backup human coverage, veterinary contact arrangements and holiday/emergency cover. Verify by private plan review.

### 8.8 Security and privacy
- WLL-SEC-001 [MUST, C0]: Internal control interfaces shall not be exposed directly to the public internet by default. Verify by network/security test.
- WLL-SEC-002 [MUST, C1]: Users shall have individual identities and least-privilege permissions; shared permanent administrator credentials are prohibited. Verify by access-control test.
- WLL-SEC-003 [MUST, C1]: Remote access shall remain disabled until a documented threat model, approved design and explicit owner authorization exist. Verify by configuration inspection.
- WLL-SEC-004 [MUST, C1]: Backups containing household data shall be protected against unauthorized access and their restoration shall be tested. Verify by restore drill.
- WLL-SEC-005 [MUST, C1]: Digital architecture shall define explicit trust zones, deny-by-default inter-zone and external data flows, and a tested method for revoking device and human access. Verify by network policy review and segmentation/revocation tests.
- WLL-PRV-001 [MUST, C1]: Each data source shall have a documented purpose, data type, access role, retention period and deletion process. Verify by data inventory review.
- WLL-PRV-002 [MUST, C1]: Audio, video, occupancy and children's personal data shall not be sent to external services by default. Any exception requires informed consent and explicit owner approval. Verify by traffic inspection and configuration review.
- WLL-PRV-003 [MUST, C1]: Residents shall have understandable notice and appropriate control over sensing and data sharing in their living spaces. Verify by privacy review and usability test.
- WLL-PRV-004 [MUST, C1]: Public project artifacts shall not contain property address, access credentials, detailed security layouts, children's identifying information or absence schedules. Verify by release checklist.

### 8.9 Local AI and automation
- WLL-AI-001 [MUST, C1]: AI functions shall be optional and their failure or shutdown shall not disable core household control. Verify by service-stop test.
- WLL-AI-002 [MUST, C0]: AI shall not be the sole decision-maker for life safety, medical emergencies, child supervision, legal guardianship or animal welfare. Verify by architecture and policy review.
- WLL-AI-003 [MUST, C1]: AI-generated recommendations that could affect equipment or safety shall require human confirmation unless a separately validated deterministic control has been approved. Verify by interaction test.
- WLL-AI-004 [SHOULD, C2]: Local AI should prioritize on-device processing and disclose when a request would leave the property network. Verify by network and UI test.

### 8.10 Family experience, accessibility and learning
- WLL-FAM-001 [MUST, C1]: Optional family projects and chores shall not be mandatory conditions of belonging, rewards or access to family affection. Verify by policy review.
- WLL-FAM-002 [MUST, C2]: The home design shall include age-appropriate autonomy and privacy for children. Verify by design review with appropriate stakeholders.
- WLL-FAM-003 [SHOULD, C2]: Provide device-free spaces or routines chosen by household members. Verify by design review.
- WLL-ACC-001 [MUST, C1]: Accessibility shall be considered for circulation, lighting, controls, interfaces, acoustics and future changes in mobility or sensory needs. Verify by accessibility review.
- WLL-FAM-004 [SHOULD, C2]: Learning displays may explain energy, water and growing systems without turning family life into compulsory monitoring or work. Verify by stakeholder review.

### 8.11 Maintenance and lifecycle
- WLL-MNT-001 [MUST, C1]: Every critical asset shall have an assigned responsible role, manual, maintenance interval, safe isolation method and recovery procedure. Verify by asset-register audit.
- WLL-MNT-002 [MUST, C1]: Critical spares, consumables, service lead times and replacement costs shall be identified before commissioning. Verify by maintenance-readiness review.
- WLL-MNT-003 [MUST, C1]: Annual operating cost and maintenance labor shall be estimated for each major subsystem before procurement approval. Verify by lifecycle-cost analysis.
- WLL-MNT-004 [SHOULD, C2]: Prefer interoperable, repairable components with replaceable parts and documented end-of-life paths. Verify by options appraisal.
- WLL-MNT-005 [MUST, C1]: Backup procedures and caregiver instructions shall be exercised periodically and updated after failures, changes or incidents. Verify by drill records.
- WLL-MNT-006 [MUST, C1]: Lifecycle cost analysis shall separately disclose cash operating costs, household labor economic cost, capital, replacement, disposal, inflation and discount assumptions; unknown values shall remain explicitly unknown rather than being silently set to zero. Verify by cost-model review and evidence audit.

## 9. Non-functional requirements
- WLL-NFR-001 [MUST]: The design shall define measurable availability and recovery targets for each C0/C1 service before detailed design approval. Verification: analysis/review.
- WLL-NFR-002 [MUST]: All time-critical alarms shall define detection, delivery, acknowledgement and escalation targets appropriate to the hazard. Verification: alarm tests.
- WLL-NFR-003 [MUST]: Critical controls shall operate without cloud availability. Verification: offline test.
- WLL-NFR-004 [MUST]: Interfaces shall be usable by a trained non-technical caregiver under stress, with plain language and clear next actions. Verification: usability test.
- WLL-NFR-005 [MUST]: System configuration and operational knowledge shall be documented sufficiently for a competent replacement maintainer. Verification: handover exercise.
- WLL-NFR-006 [MUST]: Data retention shall be limited to documented purposes and reviewed periodically. Verification: data audit.
- WLL-NFR-007 [SHOULD]: Components should support standard interfaces and avoid unnecessary vendor lock-in. Verification: architecture review.
- WLL-NFR-008 [MUST]: No subsystem shall be accepted solely on vendor claims where a critical safety or continuity requirement needs independent verification. Verification: evidence review.
- WLL-NFR-009 [MUST]: Energy, water, maintenance labor and total lifecycle cost shall be measured or estimated with assumptions explicitly stated. Verification: model and records review.
- WLL-NFR-010 [MUST]: All user-facing critical status information shall be available in a form that does not require color perception alone. Verification: accessibility test.

## 10. External interface requirements
- INT-001: Utility interfaces shall follow local provider and authority requirements.
- INT-002: Potable-water interfaces shall be designed to prevent contamination and backflow.
- INT-003: External alerting interfaces shall transmit only approved minimum information.
- INT-004: Service-provider access shall be time-bounded, logged where feasible and revocable.
- INT-005: No vendor cloud dependency may be introduced into a C0/C1 path without explicit architecture review and approval.

## 11. Verification and acceptance
Each requirement shall have a verification record, evidence artifact, test environment, result, date, reviewer and linked defects/hazards. Critical requirements require independent review by an appropriately competent person. A requirement is not verified by a passing simulation alone when physical commissioning or professional certification is required.

## 12. Open parameters — intentionally TBD
Property jurisdiction; climate; occupancy; accessibility profile; site utilities; water source; building type; animal species; aquaponics scale; critical-load list; autonomy durations; RTO/RPO; alarm response times; budget; privacy retention periods; caregiver availability; applicable codes and standards.

## 13. Change control
Changes require an ID, rationale, affected requirements, hazard impact, cost/maintenance impact, privacy impact, verification impact and approval status. Requirements shall not be silently deleted; supersede and preserve history.

## 14. Approval
Project sponsor: PENDING
Co-owner/partner review: PENDING
Safety/professional review: NOT YET APPLICABLE
Baseline status: DRAFT — not approved for procurement or construction.

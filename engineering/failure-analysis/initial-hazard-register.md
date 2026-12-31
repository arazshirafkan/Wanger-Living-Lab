# Initial Hazard Register
Status: DRAFT · Preliminary only; not a formal safety assessment.
Linked analysis: FMEA-001. IDs are stable references; current controls are proposals, not installed or verified controls.

| ID | Hazard | Potential consequence | FMEA linkage | Initial controls to investigate |
|---|---|---|---|---|
| H-001 | Fire or electrical fault | Injury, fatality, property loss | FM-004 | Code-compliant design, certified detection/protection, professional inspection |
| H-002 | Loss of aquatic life support / low dissolved oxygen | Animal distress or death | FM-012 | Independent aeration, tested backup, immediate human response |
| H-003 | Water leak or tank overflow | Flooding, electrical hazard, water loss | FM-013 | Leak detection, secondary containment, isolation and drainage |
| H-004 | Potable/non-potable cross-connection | Drinking-water contamination and illness | FM-014 | Physical separation, approved backflow prevention, inspection/testing |
| H-005 | HVAC or ventilation failure | Heat/cold stress, poor air quality | FM-015, FM-010 | Independent alarms, safe manual mode, human escalation |
| H-006 | Automation server failure | Loss of dashboard and non-independent automation | FM-007 | Independent controllers, local manual control, documented fallback |
| H-007 | Cyber compromise | Unauthorized access, data breach or unsafe operation | FM-020 | Segmentation, least privilege, updates, incident plan |
| H-008 | Caregiver overload or absence | Missed child/animal care and household duties | FM-018 | Multiple trained backups, realistic workload, professional support |
| H-009 | Animal feeder/waterer jam | Dehydration, starvation or welfare harm | FM-017 | Physical inspection, low-level/jam detection, backup supplies |
| H-010 | Incorrect AI output | Unsafe action or false reassurance | FM-021 | AI excluded from sole safety authority, human review |
| H-011 | Mains outage / grid fault | Loss of normal supply | FM-001 | Critical-load schedule, tested backup and safe load shedding |
| H-012 | Battery depleted, degraded or BMS fault | Backup unavailable during outage | FM-002 | State-of-health checks, reserve, independent alarm |
| H-013 | Inverter/transfer equipment failure | Islanding or backup distribution lost | FM-003 | Qualified design, protection coordination, commissioning |
| H-014 | Critical circuit mixed with discretionary loads | Unexpected battery depletion | FM-005 | Segregated distribution, approved load-shed logic |
| H-015 | Solar yield below model | Extended energy deficit | FM-006 | Site survey, seasonal modeling, conservative assumptions |
| H-016 | Network switch/router failure | Loss of device communication and alerts | FM-008 | Local fallback, independent device behavior, spares |
| H-017 | Sensor stuck, drifted or disconnected | False readings or missed alarm | FM-009 | Plausibility checks, calibration, independent measurement where justified |
| H-018 | Actuator/relay/valve stuck | Physical command not executed | FM-010 | Feedback, physical limits, independent interlocks |
| H-019 | Aquaponics pump failure or blocked intake | Flow stops; water quality degrades | FM-011 | Flow monitoring, maintainable bypass, spare parts, human response |
| H-020 | Remote alert not delivered or acknowledged | Hazard persists without response | FM-019 | Multi-channel escalation, heartbeat and accepted acknowledgement |
| H-021 | Greenhouse heat/frost event | Crop loss or animal welfare risk | FM-016 | Passive protection, independent monitoring, human response |
| H-022 | Backup adult unavailable / handover failure | Care responsibility not accepted | FM-018, FM-019 | Secondary backup, explicit acceptance and coordinator |
| H-023 | Backup restoration fails or backup is stale | Long recovery and loss of operational knowledge | FM-022 | Offline versioned backups and restore drills |
| H-024 | Common-cause failure or maintenance lapse | Multiple safeguards fail together or recovery delayed | FM-023, FM-024 | Diverse dependencies, asset register, drills and spares |

## Risk governance
Severity, occurrence, detectability and residual risk must be assessed by competent reviewers. A severity-5 credible hazard requires review regardless of RPN. Common-cause failures must be assessed explicitly. This register is not exhaustive and does not establish safety.

## Review status
Preliminary desk analysis only. No risk has been closed. No physical control is verified.

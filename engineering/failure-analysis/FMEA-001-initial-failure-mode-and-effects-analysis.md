# FMEA-001 — Initial Failure Mode and Effects Analysis
Status: PROPOSED / PRELIMINARY · Version 0.1.0 · 2026-12-31
Scope: conceptual home systems, continuity operations and energy resilience.
Approval: pending owner, co-owner and qualified safety review.

## 1. Purpose and limitations
This is an initial cross-system FMEA to expose failure paths before technology selection. It is not a formal safety assessment, certification, site risk assessment or proof that any control is adequate. Ratings are screening estimates made without a site, equipment, climate, occupancy or incident history. A competent reviewer must revise them.

## 2. Scoring method
Severity (S): 1 negligible; 2 minor disruption; 3 significant damage or welfare impact; 4 major injury, major property loss or serious animal-welfare consequence; 5 potential fatality, life-threatening harm or catastrophic consequence.
Occurrence (O): 1 rare; 2 unlikely; 3 plausible; 4 likely; 5 frequent. No statistical data exists yet; current values are provisional qualitative estimates.
Detection difficulty (D): 1 almost certain to detect in time; 2 high detectability; 3 moderate; 4 difficult/late; 5 unlikely to detect before consequence.
RPN = S × O × D (range 1–125). RPN is a prioritization aid only. It must never be used to dismiss a severity-5 hazard. Any credible S=5 event is a mandatory design-review item regardless of RPN. C0/C1 risks require documented safe state and human response.

## 3. Initial FMEA register
Ratings are PRELIMINARY. "Current control" means a design principle proposed for investigation, not a control already installed or verified.

| ID | Failure mode / cause | Local effect | End effect | S | O | D | RPN | Proposed prevention / detection | Safe response / owner |
|---|---|---|---|---:|---:|---:|---:|---|---|
| FM-001 | Mains outage / grid fault | Supply lost | Critical services stop | 5 | 3 | 2 | 30 | Grid status, tested backup, load tiers | Shed noncritical loads; human checks; energy lead |
| FM-002 | Battery depleted, degraded or BMS fault | Backup unavailable | Critical loads fail during outage | 5 | 3 | 4 | 60 | State-of-health checks, conservative reserve, independent alarm | Switch to approved fallback; qualified service |
| FM-003 | Inverter/transfer equipment failure | AC supply or islanding lost | Outage extends to critical loads | 5 | 2 | 4 | 40 | Qualified design, protection coordination, fault indication | Follow approved isolation procedure; electrician |
| FM-004 | Fire, thermal event or electrical fault | Smoke/heat/electric hazard | Injury, fatality or property loss | 5 | 2 | 4 | 40 | Code-compliant installation, certified detection/protection, inspection | Evacuate, call emergency services; do not troubleshoot live equipment |
| FM-005 | Critical circuit mixed with discretionary loads | Battery drains unexpectedly | Critical service interruption | 4 | 3 | 4 | 48 | Segregated distribution, load schedule, load-shed tests | Trained adult sheds approved loads; electrician |
| FM-006 | Solar yield below model due to weather/shading | Generation shortfall | Battery reserve depleted | 4 | 3 | 3 | 36 | Site survey, seasonal simulation, conservative assumptions | Grid/approved backup; reduce deferrable loads |
| FM-007 | Central server failure or corrupted storage | Dashboard/automation unavailable | Monitoring and convenience functions lost | 3 | 3 | 2 | 18 | Independent local controllers, tested backups | Use manual controls; restore verified backup |
| FM-008 | Network switch/router failure | Devices cannot communicate | Alerts and coordinated automation fail | 4 | 3 | 3 | 36 | Segmentation, local fallback, independent device behavior | Local/manual control; replace network component |
| FM-009 | Sensor stuck, drifted or disconnected | False reading | Unsafe control or missed alarm | 5 | 3 | 4 | 60 | Plausibility checks, independent sensor where justified, calibration | Fail to conservative mode; human verification |
| FM-010 | Actuator/relay/valve stuck | Command not executed | Heating, ventilation, water or pump failure | 5 | 3 | 4 | 60 | Feedback confirmation, physical limits, independent interlocks | Manual isolation/override by trained person |
| FM-011 | Pump failure or blocked intake in aquaponics | Flow stops | Water quality deteriorates; aquatic life at risk | 5 | 3 | 3 | 45 | Flow feedback, maintainable bypass, spare parts | Independent aeration and trained immediate response |
| FM-012 | Aeration failure or low dissolved oxygen | Oxygen drops | Aquatic animal distress/death | 5 | 3 | 4 | 60 | Independent aeration path, oxygen alarm, tested backup | Activate independent backup; human attends immediately |
| FM-013 | Water leak, tank crack or overflow | Water escapes | Flooding, electrical hazard, loss of water | 4 | 3 | 3 | 36 | Leak/level sensors, secondary containment, safe drainage | Isolate source; keep clear of electrical hazard |
| FM-014 | Potable/non-potable cross-connection or backflow | Contamination enters potable system | Illness | 5 | 2 | 4 | 40 | Physical separation, approved backflow prevention, inspection/testing | Stop use, isolate, notify water authority/professional |
| FM-015 | HVAC/ventilation failure in occupied space | Temperature/air quality drifts | Heat/cold stress or illness | 5 | 3 | 3 | 45 | Independent alarms, passive design, safe fallback | Move occupants to safe location; qualified service |
| FM-016 | Greenhouse heat/frost event | Crop environment out of range | Crop loss; potential animal harm if co-located | 4 | 3 | 3 | 36 | Passive protection, independent monitoring, human response | Move animals if applicable; manual protection |
| FM-017 | Feeder/waterer jam or empty reservoir | Food/water unavailable | Animal distress or death | 5 | 3 | 4 | 60 | Low-level/jam detection, physical checks, backup supply | Caregiver attends; app notification alone is insufficient |
| FM-018 | Primary caregiver unavailable or overloaded | Care tasks missed | Child/animal welfare or household safety compromised | 5 | 3 | 4 | 60 | Primary + backup coverage, workload review, professional support | Activate backup adult/service; coordinator |
| FM-019 | Remote alert not delivered or acknowledged | No human response | Hazard persists unnoticed | 5 | 3 | 4 | 60 | Multi-channel escalation, heartbeat monitoring, acknowledgement deadline | Escalate to backup person; emergency services if appropriate |
| FM-020 | Cyber compromise / stolen credentials | Unauthorized control/data access | Privacy breach or unsafe operation | 5 | 2 | 4 | 40 | Least privilege, MFA, segmentation, no public exposure by default | Revoke access, isolate affected network, incident lead |
| FM-021 | AI produces false reassurance or unsafe recommendation | Human delays response | Injury, property or animal harm | 5 | 2 | 4 | 40 | AI excluded from sole safety authority; deterministic alarms | Ignore AI for safety decisions; follow procedure |
| FM-022 | Backup restoration fails or backup is stale | Configuration/data unavailable | Long recovery and loss of operational knowledge | 3 | 3 | 4 | 36 | Offline versioned backups and restore drills | Use printed pack; rebuild from last verified copy |
| FM-023 | Common-cause event affects mains, network and communications | Multiple safeguards fail together | Cascading loss of monitoring/control | 5 | 2 | 5 | 50 | Diverse power/communications, physical separation, local manual control | On-site response; do not assume remote alarm path works |
| FM-024 | Maintenance skipped / spare unavailable | Latent degradation | Multiple failures or prolonged outage | 4 | 3 | 4 | 48 | Asset register, service intervals, spare/lead-time plan | Reduce operation safely; call service provider |

## 4. Priority actions
1. Define safe states and independent controls for fire/electrical hazards, potable-water protection, occupied-space climate and aquatic life support.
2. Design caregiver coverage and child-care arrangements independently of automation.
3. Identify common-cause failures: plant-room fire/flood, shared switchgear, shared network/control, inaccessible property and unavailable caregiver.
4. Define critical-load list and backup-power autonomy only after load measurement and site data.
5. Establish alarm acknowledgement and escalation with named roles stored privately.
6. Build a controlled test rig before any live animal or occupied-house testing.

## 5. Risk acceptance rules
- S=5: mandatory safety review, regardless of RPN.
- Any C0 item: documented safe state, independent protection where appropriate, human response and verification evidence.
- RPN >= 50: action plan and review before detailed design; this is a project screening threshold, not a universal safety threshold.
- RPN 25–49: mitigation owner and evidence required.
- RPN < 25: still review if severity is 5, legal compliance applies, or common-cause failure exists.
- Residual risk may only be accepted by the project owner after competent professional advice; legal duties cannot be waived by owner approval.

## 6. Required updates
For each row, later add site-specific cause, existing safeguards, design controls, evidence, residual S/O/D, action owner, due gate, reviewer, approval and revision date. Re-score after any design or site change. Add incidents and near misses.

## 7. Review status
Preliminary desk analysis only. No risk has been closed. No physical control is verified.

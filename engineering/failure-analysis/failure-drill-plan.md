# Failure Drill Plan
Status: PROPOSED · Controlled exercises only

## Safety rules
- No deliberate live failure of fire protection, potable-water protection, occupied-space ventilation, electrical protection or animal life-support.
- Do not test by exposing children, residents, animals or property to loss of essential service.
- Use simulation, dummy loads, isolated bench rigs and professional commissioning procedures.
- A competent person approves each test's scope, stop criteria and recovery method.
- Stop immediately if an unexpected hazard appears.

## Initial drill catalogue
| Drill ID | Scenario | Safe environment | Expected outcome | Evidence |
|---|---|---|---|---|
| DR-001 | Internet disconnected | Lab network | Local controls remain available; cloud-dependent features clearly unavailable | Test log |
| DR-002 | Home server stopped | Lab / simulated devices | Independent local control and manual process continue | Test log |
| DR-003 | Sensor disconnected/stuck | Bench simulator | Fault detected; no unsafe automated action | Fault-injection log |
| DR-004 | Alert unacknowledged | Notification test environment | Escalation follows approved role chain | Delivery/acknowledgement record |
| DR-005 | Backup restore | Isolated test instance | Recovery from verified backup succeeds | Restore report |
| DR-006 | Grid outage sequence | Simulator / qualified commissioning | Correct load-shed order and state transitions | Commissioning report |
| DR-007 | Caregiver handover | Tabletop exercise | Receiving adult accepts responsibility and finds procedures | Exercise notes |
| DR-008 | Both usual adults unavailable | Tabletop exercise only | Legal/trusted adult and animal-care cover confirmed privately | Private readiness record |
| DR-009 | Aquaponics pump/aeration loss | Empty bench rig, no animals | Independent backup and alarms function | Bench test |
| DR-010 | Feeder jam / low supply | Test material and empty feeder | Fault is discoverable and human check triggered | Bench test |
| DR-011 | Plant room inaccessible | Tabletop / simulated event | Alternative response and external service invoked | Exercise notes |
| DR-012 | Multiple common-cause failures | Tabletop / model | Hidden dependencies identified; no false assumption of remote access | Dependency review |

## Test report
Record: drill ID; requirements; hazards; approval; participants/roles; environment; setup; procedure; expected result; observed result; stop criteria; actual outcome; defects; corrective action; retest; reviewer; date. Keep private family details out of the public record.


## 3. Combined outage response matrix (revision 0.2.0)

This matrix is a planning baseline. It deliberately does not invent response times, battery thresholds or water-quality limits. Those values must be set from the selected site, equipment, species, local law and professional review.

| Drill ID | Injected scenario (simulation/tabletop unless approved) | Preconditions and safe boundary | Expected system behavior | Human action / handover | Pass criteria and evidence |
|---|---|---|---|---|---|
| DR-013 | Grid unavailable; battery/BMS unavailable | Energy simulator or approved commissioning setup; no live electrical fault | Criticality tiers and limits are visible; no assumed backup availability | Responsible adult follows approved reduced-operation/relocation plan | No critical load is falsely shown as backed up; logs and reviewed load schedule |
| DR-014 | Grid unavailable; inverter/transfer path unavailable | Simulator / qualified professional only | Fault is identified; no unsafe automatic re-transfer | Trained adult avoids equipment enclosure and calls qualified service | Safe state and escalation match approved design; commissioning record |
| DR-015 | Router and internet both unavailable | Isolated lab network | Local controllers and local protective behavior continue; remote state marked unavailable | Caregiver uses local indicators and printed instructions | No C0/C1 function depends on WAN/router; isolation log |
| DR-016 | Server and central identity unavailable | Lab environment | Domain controllers retain local fallback; no silent SAFE status | Caregiver uses authorized local/manual route | Required local tasks complete without central login; test log |
| DR-017 | Remote alert provider and primary phone unavailable | Notification test harness/tabletop | Local alarm remains; alternate human check path activates | Backup coordinator confirms receipt and responsibility | Acknowledgement recorded by a human; provider delivery alone is not a pass |
| DR-018 | Sensor invalid and actuator fails to move | Dummy load / bench simulator | FAULT/UNKNOWN surfaced; bounded safe output; no repeated blind retries | Trained person stops affected nonessential automation and escalates | Fault detected; no unsafe output; captured telemetry and test log |
| DR-019 | Water leak coincides with power/network outage | Isolated water rig/tabletop | Independent leak indication or direct inspection remains possible; no false normal status | Keep clear of electrical hazard; safe isolation only by trained person | Response card followed; no live electrical exposure |
| DR-020 | Aquaponics pump and backup aeration supply fail | Empty bench rig only | Alarm is local and distinct; backup failure is visible | Trained aquatics responder is summoned under the private plan | Alarm/acknowledgement path and dummy-load behavior verified; no animals involved |
| DR-021 | Greenhouse heat event plus controller/sensor failure | Empty greenhouse or simulation | Independent indication and passive/manual protection remain available | Caregiver follows approved manual plan; animal relocation only if applicable | Thresholds are sourced and reviewed; simulation log |
| DR-022 | Primary caregiver, phone and network unavailable | Tabletop exercise | System does not pretend automation has accepted care | Backup adult is contacted through a separate method and explicitly accepts | Named private role coverage confirmed; handover record stored privately |
| DR-023 | Both usual adults unavailable; first backup unreachable | Tabletop only; private roster | Escalation proceeds to second legally appropriate backup and separate animal-care cover | Coordinator verifies physical handover and legal authority | No care gap is treated as covered; private exercise report |
| DR-024 | Ransomware plus stale backup and no primary contractor | Isolated restore environment | Local controllers remain segmented; restore is blocked until integrity is checked | Technical lead isolates IT and uses last verified copy; alternate service engaged | Restore integrity, rollback and service fallback evidenced |
| DR-025 | Shared update/credential error affects several domains | Staging environment | Rollout halts; rollback path is available; safety boundary unaffected | Revoke compromised access and invoke change incident process | No C0 safety path changed; staged rollback report |

### Drill execution record

For each drill, add:
- unique run ID and revision of this plan;
- linked FMEA modes, hazard IDs, common-cause IDs and SRS requirements;
- approval authority and competent reviewer;
- exact environment, software/firmware versions and simulated fault;
- preconditions, expected result, stop criteria and recovery method;
- timestamped observations and logs;
- human acknowledgement and handover evidence where applicable;
- deviations, defects, corrective actions, retest and reviewer disposition.

### Universal pass/fail rules

A drill is **PASS** only if every stated expected behavior is observed and the evidence is reviewed. It is **FAIL** if a safety boundary is violated, an unsafe command is accepted, a fault is silently shown as normal, or a required human handover is not accepted. It is **BLOCKED** if the environment, qualified reviewer, safe test rig, or required site data is unavailable. A blocked test is never counted as passed.

Do not test a live hazardous condition to obtain evidence. No intentional outage of life-safety devices, potable-water protections, occupied-space ventilation or animal life-support is permitted. Use simulation, dummy loads, empty rigs, tabletop exercises and approved professional commissioning only.

## 4. Revision 0.2.0 status

DR-013..DR-025 are proposed test cases, not executed drills. No physical system exists and no field test is claimed.

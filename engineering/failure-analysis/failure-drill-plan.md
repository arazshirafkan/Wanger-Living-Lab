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

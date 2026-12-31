# Common-Cause Failure and Dependency Analysis
Status: PROPOSED / PRELIMINARY · Version 0.1.0 · 2026-12-31

## Purpose and limits
This document identifies shared dependencies that can defeat apparently redundant systems. It is a conceptual dependency analysis, not a site survey, quantitative reliability model, safety case or approved design. Every dependency and safeguard must be confirmed against the eventual property, equipment and jurisdiction.

## System-of-systems dependency map

```mermaid
flowchart TB
  GRID[Utility grid] --> ATS[Approved transfer and distribution]
  PV[PV generation] --> INV[Power conversion]
  BAT[Battery and BMS] --> INV
  GEN[Optional generator] --> ATS
  INV --> CRIT[Critical-load circuits]
  ATS --> CRIT
  CRIT --> LIFE[Independent life-safety devices]
  CRIT --> LOCAL[Local controllers and sensors]
  CRIT --> PUMP[Aquatic life-support]
  CRIT --> CLIMATE[Essential climate and ventilation]
  CRIT --> COMMS[Local communications]
  NET[Network switch and router] --> COMMS
  NET --> CTRL[Non-safety automation]
  SERVER[Local server/storage] --> CTRL
  CTRL --> DASH[Dashboard and convenience automation]
  CTRL --> ALERT[Alert relay]
  INTERNET[Internet/cloud/mobile carrier] --> ALERT
  ALERT --> HUMAN[Responsible adult / caregiver]
  LOCAL --> HUMAN
  HUMAN --> CARE[Child, resident and animal care]
  WATER[Water source and plumbing] --> POTABLE[Potable supply]
  WATER --> NONPOT[Non-potable / rain / process water]
  NONPOT --> AQUA[Aquaponics and irrigation]
  CARE --> AQUA
  CARE --> ANIMALS[Animal husbandry]
  CARE --> GREEN[Greenhouse operations]
  DOCS[Offline printed procedures] --> HUMAN
  SPARES[Spare parts and service providers] --> HUMAN
```

The diagram is a dependency map, not a wiring or plumbing diagram. Lines show functional dependency, not permission to connect systems.

## Shared dependencies and common-cause register

| CC-ID | Shared dependency / common cause | Potentially affected functions | Why redundancy may fail | Design questions / controls to verify | Linked hazards |
|---|---|---|---|---|---|
| CC-001 | One equipment room exposed to fire, flood, heat or impact | Inverter, battery, network, server, pumps | Nominally separate devices share one physical failure zone | Separate critical equipment where justified; assess fire, flood, ventilation, access and emergency isolation with professionals | H-001,H-003,H-012,H-013,H-024 |
| CC-002 | One upstream electrical board, transfer switch or protective device | Grid, PV, battery-backed circuits | All sources converge at one point | Single-line design, protection coordination, fault isolation, inspection and commissioning | H-001,H-011,H-013,H-014 |
| CC-003 | Shared battery/BMS or inverter | Multiple critical loads | Multiple circuits still depend on one conversion/storage chain | Define what remains powered after each component failure; independent certified life-safety power | H-001,H-012,H-013 |
| CC-004 | Shared router, switch, VLAN or access point | Sensors, dashboards, alerts, local control | Two apps may share the same network path | Identify truly autonomous local controls; physical/manual fallback; test network loss | H-006,H-016,H-020 |
| CC-005 | One server, database, identity provider or credential vault | Automation, configuration, logs, remote access | Replicas may share credentials, backups or admin plane | Local controllers must not require server availability for C0; offline recovery; separate admin credentials | H-006,H-007,H-023 |
| CC-006 | Internet, cloud, mobile carrier or push-notification provider | Remote alerts and remote access | Multiple notifications can share one provider or phone | Local audible/visual alarm; alternate human check; prove acknowledgement rather than delivery | H-020 |
| CC-007 | One sensor type, calibration process or environmental location | Climate, water quality, leak and safety monitoring | Identical sensors can drift together or share bad placement | Plausibility checks, independent measurement where justified, calibration records and human observation | H-017 |
| CC-008 | One actuator, valve, pump, relay or blocked pipe | Water, ventilation, aquaponics and animal systems | A backup command cannot fix a shared blocked path | Feedback, isolation, bypass only if professionally designed, accessible spares and manual response | H-018,H-019,H-002 |
| CC-009 | One water source, pressure zone, treatment stage or cross-connection | Drinking water, irrigation, aquatic systems | Multiple outlets may be contaminated by one upstream event | Physical separation, approved backflow prevention, testing and professional plumbing review | H-003,H-004 |
| CC-010 | One responsible adult or one overloaded caregiver | Children, animals, daily operations and incident response | Automation does not accept legal or practical care responsibility | Primary and backup adults, explicit handover acceptance, workload limit, paid/professional support | H-008,H-022 |
| CC-011 | One manual, password, key, phone or undocumented procedure | Recovery, shutoff, access and care | A nominal backup person cannot act without access or knowledge | Printed offline pack, secure private credential escrow, two trained adults and periodic drills | H-006,H-007,H-020,H-023 |
| CC-012 | One maintenance contractor, proprietary part or supply chain | Power, HVAC, pumps and controls | Multiple assets may have the same long lead-time part | Interoperable parts where practical, spares strategy, service alternatives and safe reduced-operation plan | H-024 |
| CC-013 | One communications path shared by alarm and acknowledgement | Detection-to-response chain | Alert may be sent but never seen or accepted | Local alarm plus distinct escalation paths; timed acknowledgement and on-site check | H-020,H-022 |
| CC-014 | One AI model or automation ruleset used across domains | Advice and non-safety automation | A shared software defect can cause correlated wrong actions | AI advisory only; deterministic interlocks; scoped permissions; human confirmation | H-010 |

## Dependency review method
For each C0/C1 function:
1. List every upstream dependency: power, protection, sensor, actuator, network, identity, water, human, documentation, spare and service.
2. Mark each dependency as single, duplicated-but-shared, or genuinely independent.
3. Identify common physical location, power source, network, credentials, vendor, maintenance activity and human owner.
4. Remove or isolate one dependency at a time in a controlled analysis; record which functions are lost.
5. Define safe state, maximum tolerable interruption, manual fallback, response owner and evidence.
6. Re-run after site selection, architecture changes, incidents or supplier changes.

## Mandatory design-review questions
- Can a C0 function remain safe if the general server, router, internet and AI are all unavailable?
- Do the two power paths share a board, transfer switch, battery, room or protection device?
- Can local alarms still alert people if the mobile carrier and cloud push service fail?
- Can a trained backup adult perform the task without the founder's phone, account or verbal explanation?
- Is there a real human who has accepted each care shift, including nights, weekends and simultaneous parental absence?
- Can a single water contamination event reach potable outlets?
- Can a fire or flood disable both primary and backup equipment?
- Are spares, service access and maintenance windows realistic?

## Review and closure rules
No dependency is considered independent merely because it has a separate product name, app, circuit label or cloud account. Independence requires an explicit failure-boundary argument and test evidence. All C0/C1 common-cause findings remain OPEN until reviewed by competent professionals and demonstrated in the eventual environment.

## Traceability
- FMEA: FM-001..FM-024.
- Hazard register: H-001..H-024.
- Requirements: WLL-RES-002, WLL-RES-004, WLL-ENE-003, WLL-ENE-004, WLL-ENE-006, WLL-CONT-005, WLL-CONT-013, WLL-CONT-014.

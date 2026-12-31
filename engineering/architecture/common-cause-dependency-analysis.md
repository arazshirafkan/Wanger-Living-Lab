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


## 7. Combined dependency scenarios (revision 0.2.0)

The table below tests combinations rather than treating each failure independently. "First response" is a high-level human action, not a wiring or repair instruction. Exact response times, reserve thresholds and service limits remain TBD until site data and qualified review exist.

| Scenario | Concurrent loss / common cause | Functions potentially lost | What must remain independent | First response and fallback | Required proof |
|---|---|---|---|---|---|
| CC-S01 | Grid outage + battery/BMS unavailable | Normal power and stored backup | Certified life-safety protection; safe manual isolation; independent human communication | Confirm people safe; follow commissioned reduced-operation/relocation plan; call qualified energy service | Energy simulation, controlled load test and professional commissioning |
| CC-S02 | Grid outage + inverter/transfer failure | Backup distribution and critical circuits | Equipment-native protections and safe evacuation/relocation | Do not open equipment; use approved emergency plan and qualified electrician | Bench simulation and commissioning records |
| CC-S03 | Grid outage + cold/heat event | Energy and indoor climate resilience | Passive protection, independent alarm and human relocation option | Move occupants if conditions may become unsafe; activate human support | Seasonal thermal/energy analysis and safe scenario exercise |
| CC-S04 | Router/switch failure + internet unavailable | Dashboard, remote alerts and device coordination | C0 protections and C1 local controllers with local fallback | Use local indicators, physical controls and printed instructions; arrange on-site check | Isolated network test |
| CC-S05 | Server/storage failure + identity service unavailable | Dashboard, history, automation orchestration and login | Local controller operation and manual operation without central credentials | Use local/manual procedure; restore only from verified offline backup | Server-off and identity-off fault injection; restore report |
| CC-S06 | Cloud/push provider unavailable + phone lost/depleted | Remote alert and acknowledgement path | Local audible/visual alarm and an independent human check route | Use the private contact tree and on-site check; do not count delivery as response | Lost-device and provider-outage tabletop/drill |
| CC-S07 | Sensor drift + actuator stuck | Monitoring and control response | Independent equipment limits, mechanical protections and human observation | Stop affected nonessential automation; trained person verifies physical state | Bench fault injection with safe dummy loads |
| CC-S08 | Plant-room flood/fire + shared power/network equipment | Multiple power, IT, pump and communications functions | Physically separated life-safety protection and a safe exit/relocation path | Evacuate when indicated; emergency services first; do not enter affected plant room | Site hazard review by qualified professionals; tabletop only until approved |
| CC-S09 | Water leak + electrical outage + pump interruption | Water service, powered pumping and some monitoring | Safe physical isolation, gravity drainage where engineered, human inspection | Keep clear of water/electrical hazards; isolate only if safe and trained; summon professionals | Tabletop and isolated water rig |
| CC-S10 | Aquaponics pump failure + aeration backup power depleted | Flow and oxygenation | Truly independent aeration source and direct trained human response | Attend immediately under species-specific contingency; move stock only under approved husbandry plan | Empty test rig; no live-animal fault injection |
| CC-S11 | Greenhouse climate controller failure + heatwave + sensor fault | Climate regulation and trustworthy telemetry | Passive shading/ventilation, independent temperature indication and human access | Use approved manual protection; move any animals to a pre-approved safe habitat | Empty greenhouse simulation and specialist review |
| CC-S12 | Primary caregiver unavailable + phone/network failure | Care coordination and remote alerts | Pre-agreed backup adult, offline contact instructions and explicit acceptance | Activate backup through independent contact method; verify physical handover | Tabletop exercise with participants who did not author the plan |
| CC-S13 | Both usual adults unavailable + first backup adult unreachable | Primary family care handover | Second legally appropriate adult and separate animal-care coverage | Coordinator activates next accepted backup; urgent local authority route if no safe adult coverage | Private tabletop and legal review; never publish identities |
| CC-S14 | Ransomware + stale backup + maintenance contractor unavailable | Data/configuration restoration and specialist support | Printed procedures, independent local controllers, exportable configuration and alternative service | Isolate affected IT; keep physical systems in safe local mode; use last verified offline copy | Isolated restore exercise and supplier/parts review |
| CC-S15 | Shared maintenance error + common credentials + simultaneous update | Multiple controllers or access paths corrupted | Independent interlocks, staged rollback and physical manual control | Stop rollout, revoke affected credentials, isolate affected non-safety network and follow recovery plan | Change-control tabletop and staged lab rollback test |

## 8. Independence test checklist

For each claimed redundant path, reviewers must answer all of the following:
- Does it use a different physical location and hazard exposure where needed?
- Does it use a different upstream power source, protection path and conversion chain?
- Does it avoid the same router, switch, identity provider, cloud, phone and credentials?
- Does it have an independent sensor or a credible human observation method?
- Does it avoid a shared valve, pipe, pump intake, cable route or actuator?
- Is a trained human available, reachable and able to access the site?
- Can the fallback be used without the founder's account, memory or presence?
- Has the dependency been isolated in a safe test or reviewed by an appropriately qualified professional?

A "no" or "unknown" answer is an open dependency, not a pass.

## 9. Revision 0.2.0 review status

Fifteen combined scenarios and an independence checklist have been added. They are analysis prompts only. No site-specific independence claim, quantitative reliability claim or safety acceptance is made.

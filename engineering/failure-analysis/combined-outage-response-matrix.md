# Combined Outage and Continuity Response Matrix
Status: PROPOSED / NOT SITE-VALIDATED · Version 0.1.0 · 2026-12-31

## 1. Purpose

Provide one cross-domain response reference for simultaneous loss of utilities, local IT, communications, controllers and human availability. This is a planning document, not an emergency instruction for an uncommissioned property. The private site-specific handbook must replace generic references with approved contacts, actual equipment labels and local emergency numbers before occupancy.

## 2. Operating principles

1. Protect people first; evacuate and contact local emergency services when required.
2. A missing signal is UNKNOWN, not SAFE.
3. C0 protections and equipment-native interlocks must not depend on the general server, AI, cloud, phone or home network.
4. A caregiver must not troubleshoot live mains equipment, battery internals, structural systems, fire systems or specialist water treatment.
5. A message delivered is not a handover. The receiving responsible adult must explicitly accept responsibility.
6. Do not restore automation solely because power or network returned. Check physical state, alarms, isolation points and affected equipment first.
7. If a critical service cannot be maintained, use the pre-approved safe relocation or professional-response plan rather than improvising.

## 3. Severity and response ownership

| Priority | Meaning | Default response owner role | Minimum response |
|---|---|---|---|
| P0 | Immediate threat to life or serious injury | Any observing adult; emergency services | Evacuate / protect people; call local emergency services |
| P1 | Critical continuity or credible animal-welfare emergency | On-duty responsible adult + domain specialist | Immediate direct check and approved fallback; escalate if not acknowledged |
| P2 | Major household service loss without immediate danger | On-duty adult + maintenance coordinator | Apply approved reduced mode; arrange qualified service |
| P3 | Convenience or nonessential function | Assigned maintainer | Defer safely; record and repair in planned window |

The final severity of a real event is determined by observed conditions and applicable emergency guidance, not by the table alone.

## 4. Failure response matrix

| ID | Failure / combination | System state expected | Immediate human response | Prohibited actions | Escalation / recovery gate |
|---|---|---|---|---|---|
| OR-001 | Grid outage only | Approved backup state; load tiers visible; unsupported loads shed as designed | Check people and immediate hazards; follow commissioned outage card | No improvised generator or electrical connections | Energy lead / licensed electrician; recovery after approved electrical checks |
| OR-002 | Grid + battery/BMS failure | Backup marked unavailable; no false autonomy estimate | Reduce only pre-approved discretionary loads; use safe relocation plan if critical service cannot continue | Do not open battery or inverter enclosure | Licensed installer; return only after inspection and test |
| OR-003 | Grid + inverter/transfer failure | Critical supply status treated as uncertain/unavailable | Protect occupants; use manual fallback only if explicitly approved | No repeated resets or bypass of protection | Licensed electrician; commissioning sign-off |
| OR-004 | Heat/cold event + power failure | Indoor climate risk escalated; telemetry freshness shown | Move people to safe accommodation when required; protect vulnerable occupants | Do not rely on a stale dashboard reading | HVAC/energy professionals; verified stable climate |
| OR-005 | Router + internet loss | Local controllers continue; remote access/alerts unavailable | Use local indicators and printed procedures; arrange an on-site check if needed | Do not assume phone push notifications will arrive | Network maintainer; verify local control before closing |
| OR-006 | Server + identity service loss | Dashboard unavailable; local domain controls remain autonomous | Use physical/local authorized controls and printed pack | Do not bypass controller interlocks or share admin credentials | Digital maintainer; isolated restore and integrity review |
| OR-007 | Phone + push provider loss | Remote alert channel unavailable; local alarm persists | Use independent contact tree or physical check | Delivery status must not be treated as acknowledgement | Backup coordinator; explicit acceptance logged privately |
| OR-008 | Sensor fault + actuator jam | Domain marked FAULT/UNKNOWN; no unsafe retry loop | Stop affected nonessential automation; inspect only within caregiver competence | No forced actuator, valve or electrical repair | Domain specialist; sensor/actuator proof test |
| OR-009 | Leak + power/network loss | Leak state cannot depend on cloud; manual observation available | Keep clear of electrical hazards; isolate water only if safe and trained | Never enter standing water near electrical equipment | Plumber/electrician as indicated; dry/inspect before reset |
| OR-010 | Aquaponics pump + backup aeration failure | Aquatic support status is critical; alarm and human response path required | Trained aquatics responder attends immediately and follows species-specific contingency | No guessed chemical dosing or unapproved relocation | Aquatics specialist/veterinarian; measured water-quality recovery |
| OR-011 | Greenhouse controller + sensor failure during heat/frost | Climate state uncertain; passive/manual protection available | Follow approved manual shading/ventilation/frost procedure | No assumptions based on stale telemetry | Greenhouse specialist; independent readings stable |
| OR-012 | Primary caregiver + phone/network failure | Care coverage not assumed | Activate alternate contact method and confirm backup adult acceptance | No assumption that automation is supervising children or animals | Continuity coordinator; physical handover confirmed |
| OR-013 | Both usual adults unavailable + first backup unreachable | Care coverage remains OPEN until accepted | Activate second legally appropriate adult; separately arrange animal-care service | No child or animal left under software-only supervision | Private coordinator/legal arrangement; documented accepted handover |
| OR-014 | Ransomware + stale backup + contractor unavailable | Central IT isolated; local controllers remain segmented | Keep local/manual service; use printed procedures; engage alternate provider | Do not reconnect unverified backups or restore compromised credentials | Security lead; clean restore and access revocation verified |
| OR-015 | Plant-room fire/flood + communications loss | Assume multiple systems and routes may be unavailable | Evacuate when indicated; call emergency services from safe location | Do not enter affected room to save equipment | Emergency services and qualified assessors; formal re-entry clearance |
| OR-016 | Shared update or credentials compromise | Affected rollout halted; access revoked; independent protections unchanged | Use approved incident procedure; preserve evidence | No uncontrolled mass update or shared permanent admin login | Security lead; staged rollback and access review |

## 5. Human handover state machine

A care assignment has exactly one of these states:

- **UNASSIGNED:** no responsible adult has accepted; this is a coverage gap.
- **OFFERED:** request sent; still a coverage gap.
- **ACCEPTED:** named authorized adult explicitly accepts the duty and time window.
- **ACTIVE:** handover is physically/operationally in effect and the adult has required information.
- **TRANSFER_PENDING:** replacement is requested but not accepted; current accepted adult remains responsible where possible.
- **CLOSED:** duty ended after explicit handback or confirmed replacement.

No app event, automated status, read receipt or notification delivery can transition OFFERED to ACCEPTED. If the current adult cannot continue and no replacement accepts, escalate to the private emergency-care plan and relevant local authority/service. Child-care legal validity must be confirmed in the actual jurisdiction.

## 6. Recovery gate

Before returning an affected subsystem to NORMAL:

- immediate hazard is controlled and any required professional clearance is obtained;
- people are safe and animal welfare has been directly checked by a competent person;
- water supply/quality is confirmed where relevant;
- affected equipment, protective devices, sensors, actuators and manual isolation points are physically checked;
- temporary bypasses and maintenance isolations are identified and removed only by authorized personnel;
- alarms and communications are tested, including acknowledgement;
- configuration is restored from a verified source and access credentials are rotated where compromise is suspected;
- the responsible adult accepts the current operating state;
- incident, corrective action and FMEA/hazard updates are recorded.

## 7. Metrics that must be set before site commissioning

Do not invent universal values. The site-specific design must define and justify:
- maximum tolerable interruption for every C0/C1 function;
- detection, acknowledgement and human-arrival targets;
- backup-power reserve and autonomy by season and load tier;
- water reserve and safe operating duration;
- temperature, humidity and water-quality limits for each actual species and space;
- RTO/RPO for local data and configuration;
- maintenance response and spare-part lead-time targets;
- caregiver shift coverage and backup activation criteria.

Each target needs a source, owner, validation method and professional review where applicable.

## 8. Privacy and publication

Keep names, phone numbers, exact addresses, access maps, medical/child-care records, animal treatment records and absence calendars in a protected private copy. The public repository stores roles and procedures only.

## 9. Traceability

- FMEA: FM-001..FM-024.
- Hazards: H-001..H-024.
- Common-cause analysis: CC-001..CC-014 and CC-S01..CC-S15.
- Drills: DR-001..DR-025.
- SRS: WLL-CONT-001..014; WLL-RES-001..012; WLL-HOM-001..008; WLL-ENE-001..010; WLL-SEC-001..005; WLL-WAT-001..007; WLL-CLM-001..005.

## 10. Status

This matrix is proposed and not site-validated. No physical tests, human coverage roster, legal care arrangement, equipment selection or safety approval is claimed.

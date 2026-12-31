# Continuity Architecture and Absence Scenarios
Status: PROPOSED · Version 0.1.0 · 2026-12-31

## 1. Design objective
The home must remain understandable, safe and maintainable when the founder is absent, when one usual adult is unavailable, or when all usual adults are temporarily unavailable. This means continuity of human care and household operations, not a claim that children or animals can be left alone for months.

## 2. Non-negotiable boundary
- Children must always have responsible, legally appropriate adult care. The home automation system is not a guardian, babysitter or emergency responder.
- Animals require species-appropriate human observation, feeding, cleaning and veterinary care. Automated feeders and cameras cannot establish welfare by themselves.
- A six-month absence is a human continuity and care-planning problem. No responsible design can promise six months of unattended family or animal care.
- Private names, addresses, medical details, custody/guardianship documents, access codes and absence calendars must not be stored in this public repository.

## 3. Continuity architecture layers
### Layer A — People and authority
Define primary and backup responsible adults, decision authority, emergency contacts, child-care handover, animal-care coverage, transport, medical coordination where relevant, and professional services. Every role has a backup and an acceptance/confirmation mechanism. A message sent is not a handover; the receiving adult must acknowledge and accept responsibility.

### Layer B — Operating procedures
Maintain concise instructions for daily, weekly and monthly routines; safe shutdown; emergency response; equipment isolation; animal care; greenhouse care; consumables; deliveries; and recovery. Each procedure states what a trained non-specialist may do and what must be escalated.

### Layer C — Independent technical services
Life-safety protection and equipment-level interlocks remain independent of general-purpose server, AI, internet and home automation. Critical local functions continue offline. Manual controls remain available to authorized people.

### Layer D — Monitoring and escalation
Use local alarms first. Remote alerts are an optional, explicitly approved channel. Each critical alert has a severity, intended recipient role, acknowledgement window, backup route and final escalation. If the communication channel is down, the plan must include an on-site or alternative human check.

### Layer E — Resources and maintenance
Keep a current asset register, manuals, consumables, critical spares, service contacts, maintenance calendar and a ring-fenced reserve for essential repairs. A caregiver should not be expected to diagnose or repair mains electrical, structural, fire-protection or specialist aquaculture faults.

### Layer F — Knowledge and recovery
Keep printed quick guides and offline copies of critical procedures. Back up configuration and records in at least two independent locations, one offline/immutable where practical. Test restoration. Train more than one adult for each critical routine.

## 4. Operating modes
| Mode | Purpose | Entry condition | Required behavior |
|---|---|---|---|
| NORMAL | Ordinary family life | Residents in routine operation | Full normal service; no unnecessary alerts |
| OWNER-AWAY | Founder absent, other adult available | Planned or unplanned absence | Shift responsibilities; remove founder-only dependencies; alert current responsible adult |
| CAREGIVER | Trained substitute adult assumes agreed duties | Explicit handover accepted | Simple interface, limited permissions, current task list and escalation |
| EMERGENCY | Immediate threat or major service failure | Confirmed critical event | Safety-first instructions; contact humans/emergency services; convenience automation disabled |
| MAINTENANCE | Planned work or known fault | Authorized isolation | Affected subsystem isolated; compensating controls and notices active |
| RECOVERY | Return after outage/fault | Cause controlled and site checked | Verify physical state, logs, alarms, water/animal welfare, backups and maintenance before NORMAL |

Mode selection must never silently remove protection. Transitions are logged. A mode may be entered automatically only when its consequences are safe and unambiguous; human acceptance is required for care handover.

## 5. Absence scenario A — Founder unavailable, partner/co-parent present
**Goal:** the other adult remains the decision-maker for family life without becoming the unpaid system administrator.

Required before this scenario is considered ready:
1. A shared, understandable household dashboard with a concise "what needs attention" view.
2. Critical routines automated only where a safe fallback and human check exist.
3. A trained backup adult or service contact for technical and animal-care tasks.
4. Access to manuals, warranty/service information, utility shutoffs and emergency procedures.
5. Financial authority and emergency repair budget agreed privately.
6. No essential login, password, subscription, recovery key or knowledge held only by the absent founder.
7. No expectation that the present adult must maintain every subsystem personally.

If the present adult is overwhelmed, sick, travelling or otherwise unable to respond, scenario B or C is activated. The home does not assume that one adult can absorb every task.

## 6. Absence scenario B — Either usual adult unavailable; the other adult needs support
Trigger examples: illness, hospitalization, travel disruption, caregiver exhaustion, urgent family event.
- The other adult remains supported by named backup adults and professional services.
- Activate pre-agreed help for transport, meals, childcare, animal care, deliveries and essential maintenance as applicable.
- Reduce optional workloads: pause nonessential greenhouse production, experiments, decorative water features and discretionary energy use.
- Do not require the remaining adult to perform specialist repairs.
- Review household needs daily during an active incident; step down only after an explicit handover.

## 7. Absence scenario C — Both usual adults unavailable
This is a pre-arranged human handover, not an automation mode that leaves children alone.
1. The designated legally appropriate adult accepts responsibility for the children and receives required private information through a secure channel.
2. A separate backup adult is identified and reachable.
3. A child-care handover pack covers routines, school/transport, emergency contacts, relevant medical instructions, consent/authority documents and communication preferences. Keep it private and current.
4. Animal care is handed to a named competent adult or contracted service, with feeding, welfare, cleaning and veterinary instructions.
5. Household access is granted only to the minimum required areas and for a defined period; credentials are individually issued and revocable.
6. The caregiver receives a one-page daily checklist and clear emergency contacts, not a complex engineering dashboard.
7. A coordinator confirms each handover, checks coverage and arranges replacement if a caregiver becomes unavailable.
8. The plan includes the possibility that the first designated adult cannot be reached. No single-person assumption.
9. The plan is reviewed after major life changes and exercised as a tabletop scenario.

The legal validity of guardianship, parental authority, consent and emergency arrangements depends on the jurisdiction and must be confirmed with a qualified local professional.

## 8. Scenario D — Internet outage
Local controls, local dashboards, local schedules and independent protective devices continue. Remote alerts may be unavailable. A local alarm and human check remain. No cloud login is needed for essential operation.

## 9. Scenario E — Local server outage
Equipment-level controllers and protective interlocks continue independently. Manual controls are available. Caregiver uses printed instructions. Restore from tested backup only after checking the cause and integrity.

## 10. Scenario F — Power outage
The energy system sheds Tier 3 then Tier 2 loads according to approved rules. Critical loads use engineered backup. Human response is activated before reserve limits are reached. If backup cannot sustain a critical service, use the preplanned safe relocation or professional service response.

## 11. Scenario G — Multiple failures / inaccessible property
Do not assume the same network, power room, access route or caregiver remains available. The response plan includes a second route, alternative communication method and external support. For fire, flooding, structural damage or suspected electrical danger, people leave and emergency services take priority over saving equipment.

## 12. Role and responsibility model
| Role | Primary responsibility | Must not be assumed to do |
|---|---|---|
| Household coordinator | Confirm coverage, handovers, supplies and escalations | Specialist technical repair |
| Child-care responsible adult | Direct care and legally appropriate decisions | Technical plant-room work |
| Animal-care adult/service | Daily observation, feeding, hygiene, welfare escalation | Unqualified medical treatment |
| Technical maintainer | Approved maintenance and fault isolation | Child supervision or guardianship |
| Licensed professional | Regulated design, repair, inspection and certification | Unrelated household duties |
| Backup coordinator | Replace unavailable role and confirm handover | Assume responsibility without explicit acceptance |

One person may hold more than one role only if workload and competence are realistic. Roles must be assigned privately.

## 13. Continuity metrics to set later
For each C0/C1 service: maximum tolerable interruption, detection time, alarm delivery target, acknowledgement window, human arrival/response target, RTO, RPO, backup autonomy and maximum period before a physical check. Values are TBD until hazard analysis, site data and real caregiver availability are known.

## 14. Readiness checklist
- [ ] Child-care authority and backup confirmed privately.
- [ ] Animal-care primary and backup confirmed.
- [ ] All critical procedures printed and available offline.
- [ ] More than one adult trained on critical routines.
- [ ] Utility shutoffs and emergency contacts documented privately.
- [ ] Critical spares and emergency repair funds identified.
- [ ] Remote access and caregiver permissions tested and revocable.
- [ ] Internet, server, power and alert failures exercised safely.
- [ ] Full absence handover rehearsed.
- [ ] Review date and plan owner assigned.

No readiness box is currently verified. This is a target architecture, not an implemented service.

# Wanger Continuity System
Status: PROPOSED · Priority: Critical

Detailed scenario and role architecture: see [Continuity Architecture and Absence Scenarios](continuity-architecture-and-scenarios.md). This file remains the concise requirements summary; the linked document is the operating design.

## Objective
Keep essential household services safe and understandable during owner absence, infrastructure failure or emergency, without pretending that a house can replace responsible humans.

## Operating modes
NORMAL: residents operate the home normally.
OWNER-AWAY: a resident is away; nominated contacts receive only necessary alerts.
CAREGIVER: a trained person receives simplified controls and procedures.
EMERGENCY: predefined safe actions, escalation and contact instructions.
MAINTENANCE: affected automation is isolated and manual procedures are active.
RECOVERY: verify equipment, data, alarms and safe return to normal.

## Scenarios to design separately
A. Founder unavailable; another responsible adult is present.
B. One adult is unavailable and the other needs external practical support.
C. All usual adults are unavailable; prearranged trusted/legal guardians and caregivers take over.
D. Internet unavailable.
E. Local server unavailable.
F. Mains power unavailable.
G. Multiple simultaneous failures.

## Required continuity pack
One-page emergency quick guide; contact tree and authority/escalation rules; privately held utility isolation maps; plain-language operating guides; daily/weekly/monthly checks; animal feeding, welfare and veterinary procedures; equipment inventory, manuals and spare parts; maintenance schedule, service providers and reserve budget; offline and printed copies.

## Human responsibility
Children require responsible adult supervision and legally valid care arrangements. Animals require competent daily observation and care appropriate to species. Automation may alert and reduce routine workload; it cannot be the sole caregiver.

## Metrics to define
Maximum tolerable interruption; detection time; human response target; recovery time objective (RTO); recovery point objective (RPO); autonomy duration for essential loads; caregiver training completion.

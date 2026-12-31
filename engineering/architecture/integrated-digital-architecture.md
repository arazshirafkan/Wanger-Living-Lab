# Wanger Living Lab — Integrated Digital Architecture
Status: PROPOSED / NOT APPROVED · Version 0.1.0 · 2026-12-31

## 1. Purpose and design boundary
Define a technology-neutral, local-first digital architecture for the future property. This is a logical architecture and security baseline, not a network installation plan, electrical/control wiring design, product selection or authorization to deploy. No platform or vendor is selected.

## 2. Architectural invariants
1. C0 life-safety functions use certified, purpose-built equipment and independent protective mechanisms. They never depend on the general-purpose server, AI, cloud, mobile app or general network.
2. C1 local controls continue safely without internet, DNS, cloud identity or the main application server.
3. The integration/orchestration layer may coordinate non-safety functions; it cannot bypass equipment interlocks or safety limits.
4. Manual control and physical isolation remain available to authorized residents/caregivers.
5. Loss of telemetry is displayed as UNKNOWN/STALE, never silently as SAFE.
6. AI is advisory by default. It has no direct write access to safety-critical control interfaces.
7. Every external data flow is denied by default, purpose-limited, documented and explicitly approved.
8. Recovery restores a known-good configuration only after physical state and protective devices are checked.

## 3. Logical layers

| Layer | Responsibility | Failure boundary |
|---|---|---|
| L0 Physical and certified safety | Protective devices, local equipment controls, mechanical safeties, physical shutoffs | Independent of IP network and application server |
| L1 Domain controllers | Energy, HVAC, water leak/level, greenhouse and aquaponics local controllers | Local autonomy, bounded outputs, watchdog and safe defaults |
| L2 Integration bus | Local event/message transport and non-safety automation | May fail without disabling L0/L1 |
| L3 Data services | Time-series, event log, configuration repository, local backup | Rebuildable; no direct actuation authority |
| L4 Applications | Resident dashboard, caregiver UI, maintenance console | Convenience/operations layer; not required for local protective behavior |
| L5 Governance | Identity, authorization, audit, updates, inventory, privacy and change control | Administrative controls; local safe behavior persists during outage |

## 4. Domain separation and trust zones

| Zone | Contents | Default policy |
|---|---|---|
| Z0 Safety/equipment | Certified fire/CO/security alarms and equipment-native protections | No inbound commands from general IT; interfaces only where manufacturer-approved |
| Z1 Critical local control | Local HVAC/energy/water controllers | No direct internet; allowlisted local peers; strict command validation |
| Z2 Building automation | Non-safety automations, sensors and actuators | Segmented from user and guest devices |
| Z3 Core services | Local broker, time-series, dashboard, backup | No direct route to Z0; least privilege |
| Z4 Resident devices | Phones, tablets, household computers | Access through authenticated application/API |
| Z5 Guest/IoT untrusted | Guest Wi-Fi and low-trust devices | Internet-only or isolated; no lateral access to controls |
| Z6 Admin/maintenance | Dedicated admin endpoint and temporary service access | MFA, named accounts, time-bound elevation, logged changes |
| Z7 External/egress | Internet, optional remote relay and vendor support | Deny by default; explicit allowlist and owner approval |

These are logical trust zones, not a proposed VLAN numbering or a physical network configuration.

## 5. Control and data flow

```mermaid
flowchart TB
  SAFE[Certified independent safety devices] --> HUMAN[Residents / caregiver]
  EQUIP[Equipment-native protections] --> ACT[Local domain controller]
  SENSOR[Local sensors] --> ACT
  ACT --> DEVICE[Bounded local actuators]
  ACT --> BUS[Local integration bus]
  BUS --> DATA[Local data services]
  DATA --> UI[Resident and caregiver interfaces]
  ID[Local identity and policy] --> UI
  ID --> BUS
  UI -->|authorized non-safety request| BUS
  AI[Optional local AI advisory] -->|recommendation only| UI
  WAN[Internet / vendor cloud] -. denied by default .-> DATA
  WAN -. no direct safety path .-> ACT
```

A user command is authenticated, authorized for the specific asset and action, validated against local limits, logged and acknowledged. If policy, identity, freshness or controller state cannot be confirmed, the command is rejected and the device retains its safe local behavior.

## 6. Identity and access model
- Unique human identity for each resident, caregiver and maintainer; no shared permanent admin account.
- Role examples: resident, child/limited, caregiver, maintenance, system administrator, auditor. Final roles depend on age, law and household consent.
- Least privilege by domain and action; read access does not imply write access.
- Caregiver permissions are scoped to assigned tasks and expire automatically.
- Admin elevation is time-bound, MFA-protected and logged.
- Local break-glass access is sealed, documented and reviewed after use; it must not be a single undocumented password.
- Remote access remains disabled until threat model, co-owner approval, legal review and a tested revocation procedure exist.

## 7. Data classification and lifecycle

| Class | Examples | Default handling |
|---|---|---|
| D0 Public | Public manuals, non-sensitive project docs | May be public after release review |
| D1 Operational | Device health, energy/water totals, faults | Local storage; role-limited; short justified retention |
| D2 Personal | Presence, routines, room occupancy, resident preferences | Minimize; local only; explicit purpose and retention |
| D3 Highly sensitive | Audio/video, children's data, access events, health or absence details | Off by default; strict access; no external transfer by default |

For each field record purpose, source, owner role, consumers, retention, deletion, backup and external-egress status. Public GitHub must never contain household addresses, credentials, detailed security layouts, children's identifiers, health records or absence schedules.

## 8. Resilience and recovery
- Domain controllers must boot and perform local fallback without the main server.
- Store critical configuration in versioned, exportable formats with signed/checksummed offline backups.
- Maintain at least one encrypted offline backup separated from the primary equipment location; protect recovery keys through a private, documented custody process.
- Restore into an isolated environment first; compare configuration, firmware provenance and physical state before reconnecting.
- Use UPS only for appropriately designed IT loads; it is not a substitute for certified life-safety backup.
- Time synchronization loss must not break local control; mark timestamps as uncertain.
- Updates are staged, verified, reversible and scheduled with a human present.
- Maintain asset inventory, firmware versions, support dates, configuration exports and service contacts.

## 9. Threat model (initial)
| Threat | Impact | Initial controls | Evidence required |
|---|---|---|---|
| Compromised IoT device | Lateral movement or false sensor data | Zone isolation, allowlists, signed updates, anomaly monitoring | Segmentation and device-revocation test |
| Stolen resident phone | Unauthorized dashboard access | MFA, device revocation, short sessions, minimal local cache | Lost-device drill |
| Compromised admin account | Broad configuration change | Separate admin identity, MFA, time-bound elevation, offline recovery | Privilege escalation test |
| Malicious/compromised vendor cloud | Data exposure or remote command | No default egress, no cloud C0/C1 dependency, local controls | Egress inspection |
| Ransomware on server | Loss of dashboards/configuration | Immutable/offline backup, segmented controllers, tested restore | Restore drill |
| Bad update/configuration | Service outage or unsafe command | Staging, signed artifacts, rollback, change approval | Failed-update recovery test |
| Sensor drift/spoofing | Incorrect automation | Plausibility bounds, independent checks for critical variables, human inspection | Sensor fault injection |
| AI hallucination/prompt injection | Unsafe recommendation | Advisory-only, no safety write path, source labeling, confirmation | AI isolation test |
| Insider or caregiver overreach | Privacy breach or unsafe actuation | Task-scoped permissions, logs, expiry, resident oversight | Access review |
| Network outage or clock drift | Loss of integration/telemetry | Local controllers, local timekeeping, stale-data indication | Isolation test |

## 10. Technology evaluation, not selection
Evaluate candidate components only after site-independent requirements and threat model review. Compare: offline behavior; local API; protocol openness; security update history; signed update support; role/access model; export/restore; power draw; maintainability; documentation; end-of-life policy; cost over ten years; caregiver usability. Home Assistant, MQTT, Node-RED and PostgreSQL remain candidates only, not decisions.

## 11. Acceptance and verification gates
- Demonstrate each C1 controller's safe local behavior with internet, central server and integration bus disconnected.
- Prove no route from guest/IoT zones to critical control interfaces.
- Prove a caregiver can use local controls and printed procedures without founder credentials.
- Test backup restore with the primary server unavailable.
- Inspect egress and prove no unapproved household data leaves the property.
- Verify that AI service shutdown has no effect on protective functions.
- Complete professional review for interfaces to regulated or life-safety systems.

## 12. Open decisions and non-goals
Site topology, equipment protocols, exact segmentation, local identity implementation, backup media, update mechanism, remote alert policy, retention periods, hardware, software versions and budget remain TBD. No cloud, vendor, product, hardware or paid service is selected. No remote access, deployment or installation is authorized.

## 13. Traceability
Related requirements: WLL-HOM-001..006; WLL-RES-002..005, WLL-RES-012; WLL-SEC-001..004; WLL-PRV-001..004; WLL-AI-001..004; WLL-NFR-003, WLL-NFR-005, WLL-NFR-007; INT-003..005.

# ADR-0002: Local-first architecture
Status: PROPOSED · Date: 2026-12-31

## Context
Internet outages, cloud vendor changes, privacy concerns and account lockouts can disrupt household systems.

## Decision proposed
Essential automation and control should operate on the local network without internet access. Cloud connectivity, if later justified, is optional and limited to explicitly approved functions such as remote alerts or updates.

## Requirements
- Local control for critical automations.
- No cloud-only dependency for life-safety functions.
- Documented local credentials and recovery, stored securely outside this public repository.
- Segmented networks for operational technology, personal devices and guest access.
- Signed, tested and reversible updates where feasible.
- Local backups and tested restore procedures.

Local-first does not automatically mean secure; threat modeling and maintenance remain mandatory.

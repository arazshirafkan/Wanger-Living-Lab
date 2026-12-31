# Security and privacy architecture
Status: PROPOSED

## Threat model
Consider unauthorized physical access, compromised smart devices, weak passwords, malicious updates, lost phones, insider misuse, remote account takeover, exposed cameras/microphones, ransomware and loss of backups.

## Baseline controls
Unique accounts; least privilege; MFA where available; separate networks for IoT, personal devices, guests and administration; no direct internet exposure of internal control panels; secure update and vendor lifecycle policy; encrypted backups and tested recovery; local logs with retention limits and access controls; physical protection of network, electrical and control cabinets; documented credential recovery stored outside this public repository.

## Privacy
Collect only what is needed. Prefer occupancy-neutral sensors over cameras where practical. Establish resident consent, access rights, retention periods and deletion procedures. Children deserve age-appropriate privacy.

## Remote access
Disabled by default until a threat model and explicit approval exist. If enabled later, use a maintained secure access method, strong identity controls and limited scope. Emergency alerts should disclose the minimum necessary information.

## Public repository rule
Never publish exact property address, floor plans showing security details, camera positions, credentials, medical information, schedules that reveal absence, or contact details for children.

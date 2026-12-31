# Smart home requirements
Status: PROPOSED

## Functional needs
One understandable resident interface; separate simplified caregiver interface; manual controls at equipment or local panels for critical functions; local schedules; clear alarms with severity, cause, action and acknowledgement; accessible interaction through physical controls, readable labels and low-complexity workflows.

## Non-functional needs
Core functions work without internet. Graceful behavior when the automation server is down. Least-privilege access and individual accounts. Audit trail for important configuration changes. Tested backup and restore. No single point of failure for critical safety functions.

## Candidate platform evaluation
Evaluate Home Assistant and alternatives through a bench prototype. Assess local control, supported devices, update process, backup, security, accessibility, power consumption, documentation and long-term maintainability.

## Anti-patterns
Cloud-only switches for essential loads; hidden automations; one shared admin password; voice-only control; AI deciding safety-critical actions; unsupported devices with no manual fallback.

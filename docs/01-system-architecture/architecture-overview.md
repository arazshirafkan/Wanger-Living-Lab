# System architecture overview
Status: PROPOSED

## Architecture goals
Modularity, clear ownership, local operation, safe degradation, observability, repairability and understandable controls.

## Logical layers
1. Physical layer: building fabric, electrical distribution, pumps, valves, HVAC, sensors and actuators.
2. Local control layer: independent controllers for equipment and safety functions.
3. Integration layer: local message bus and automation orchestration for non-safety-critical coordination.
4. Data layer: local time-series and event storage with retention limits and backup.
5. Application layer: resident panel, caregiver interface, maintenance dashboard and alerting.
6. Governance layer: identities, permissions, change control, logs and documented procedures.

## Proposed domains
Wanger Core; Energy; Climate; Water; Greenhouse; Aquaponics; Habitat; Security; Local AI; Continuity; Operations.

## Critical design rule
Do not put all critical functions behind one central server, one network switch, one cloud account or one AI model. Independent equipment protections and manual controls must remain effective when orchestration is unavailable.

## Technology selection
Home Assistant, MQTT, Node-RED, PostgreSQL and local compute are candidates for evaluation, not approved choices. Compare support lifecycle, security, offline behavior, interoperability, complexity, power use and caregiver usability before selection.

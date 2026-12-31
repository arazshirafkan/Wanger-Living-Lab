# Time-Window Care Coverage Validation
Status: PROPOSED — synthetic schedule only; no real roster is recorded.

## Why a second model exists
The weekly role-capacity simulator catches aggregate workload shortfalls but cannot detect two duties assigned to the same person at the same time. The time-window validator models each distinct resource separately using pseudonymous IDs and checks overlapping task windows.

## Input contracts
- Task slots: `tools/data/care-task-slots-sample.csv`.
- Availability: `tools/data/care-resource-availability-sample.csv`.
- Each task has timezone-aware start/end timestamps, criticality, required people, eligible roles and a guardian-required flag.
- Each availability row represents one pseudonymous resource and a time window. A resource cannot cover two simultaneous duties.
- Guardian-required duties are restricted to parent A, parent B or trusted guardian roles. A contractor or care provider cannot satisfy this requirement.

## Matching
The validator splits the timeline at every task/availability boundary. Within each segment it performs deterministic maximum bipartite matching between required task-person units and available unique resource IDs. It reports uncovered person-hours and guardian-gap segments.

## Run
```bash
python tools/care_schedule_validator.py --self-test
python tools/care_schedule_validator.py tools/data/care-task-slots-sample.csv --availability-csv tools/data/care-resource-availability-sample.csv
```

## Privacy and legal safeguards
Real resource IDs must be pseudonymous and mapped to people only in a private, access-controlled plan. Never commit names, contact details, exact family schedules, health information, children's information, addresses or access credentials. A role label or schedule match does not establish legal guardianship, consent, competence, safe staffing ratio, availability acceptance or employment status.

## Known limitations
The model does not assess statutory child/adult staffing ratios, rest-period law, fatigue, sleep disruption, travel time, handover quality, illness, emergency response, relationship suitability, background checks, safeguarding, or whether the stated availability is truthful and sustainable. It only validates the supplied time windows. Both co-owners and qualified local professionals must approve any real continuity plan. Children and animals must never be left dependent on this model.

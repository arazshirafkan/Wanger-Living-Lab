# Wanger Living Lab — engineering tools

All tools are preliminary screening aids. None is a construction design, safety certification, regulatory approval or equipment-sizing authorization.

- [Original energy model](energy_simulator.py): chronological load/PV/battery screening.
- [Energy resilience model](energy_resilience_simulator.py): critical-load autonomy, flexible load shedding and sensitivity analysis.
- [Care and maintenance coverage model](care_coverage_simulator.py): weekly role-based workload and parent-absence scenarios.
- [Time-window care validator](care_schedule_validator.py): detects overlapping assignments and guardian-only coverage gaps using pseudonymous resources.
- [Energy data quality checker](energy_data_quality.py): validates time-series provenance, timezone, intervals, ordering and gaps.
- [Lifecycle cost simulator](lifecycle_cost_simulator.py): separates cash costs from household labor economic cost and models replacement/disposal.
- [Water balance model](water_balance_simulator.py): rain capture, non-potable demand and storage balance.
- [Climate model](climate_simulator.py): separate house/greenhouse single-zone temperature and moisture screening.

## Run
All tools use Python 3.10+ standard library only. Run each self-test before using it:
```bash
python tools/energy_simulator.py --self-test
python tools/energy_resilience_simulator.py --self-test
python tools/care_coverage_simulator.py --self-test
python tools/care_schedule_validator.py --self-test
python tools/energy_data_quality.py --self-test
python tools/lifecycle_cost_simulator.py --self-test
python tools/water_balance_simulator.py --self-test
python tools/climate_simulator.py --self-test
```

Synthetic end-to-end examples:
```bash
python tools/energy_resilience_simulator.py tools/data/energy-resilience-sample.csv --battery-kwh 12 --interval-hours 1 --sensitivity --output /tmp/energy-resilience.json
python tools/care_coverage_simulator.py tools/data/care-coverage-sample.csv --role-capacity-csv tools/data/role-capacity-sample.csv --output /tmp/care-coverage.json
python tools/care_schedule_validator.py tools/data/care-task-slots-sample.csv --availability-csv tools/data/care-resource-availability-sample.csv --output /tmp/care-schedule.json
python tools/energy_data_quality.py tools/data/energy-data-quality-sample.csv --expected-interval-minutes 60
python tools/lifecycle_cost_simulator.py tools/data/lifecycle-cost-sample.csv --horizon-years 20 --sensitivity --output /tmp/lifecycle-cost.json
```

Sample data is synthetic and must not be presented as site evidence. Replace it with measured or authoritative local data and document every assumption. The care model uses abstract roles and scenario-level shared weekly capacity only; it is not a legal guardian roster, 24/7 schedule or confirmed provider capacity. See the [energy method](../engineering/energy/energy-resilience-simulator-method.md) and [continuity capacity model](../engineering/continuity/continuity-capacity-and-cost-model.md).


All sample files are synthetic fixtures. The time-window validator uses distinct pseudonymous resources but does not establish legal guardianship, safe staffing ratios, rest rules or actual availability. The lifecycle model rejects blank values and requires evidence classes; its synthetic results are not a budget. Real-site measurement and evidence protocols: engineering/energy/real-site-data-capture-and-quality.md; engineering/continuity/time-window-care-coverage-validation.md; engineering/maintenance/lifecycle-cost-model-method.md.

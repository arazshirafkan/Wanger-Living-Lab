# Energy simulation workspace

Run with Python 3.10+ (standard library only):

```bash
python tools/energy_simulator.py --self-test
python tools/energy_simulator.py data/energy-sample.csv --battery-kwh 8 --interval-hours 6 --output results/demo.json
```

CSV intervals must be equal-duration and the `--interval-hours` value must match the data. Required columns: `timestamp,load_kwh,pv_kwh,grid_available,critical_load_kwh`; optional `scenario` groups rows such as winter/summer or outage cases. Energies are kWh per interval, not kW. `critical_load_kwh` must be a subset of total load. Grid availability is 1 or 0.

The example data is synthetic and intentionally small. It is not representative of a real property. The simulator prioritizes critical load when the battery is discharging, enforces minimum state of charge and charge/discharge power limits, and reports unmet critical energy explicitly. It does not model AC/DC topology, phase imbalance, inverter startup, reactive power, battery thermal dynamics, generator behavior, detailed PV weather, demand response latency or electrical protection. Do not use it to specify or install equipment.

For seasonal work, provide chronological measured or sourced 15-minute/ hourly data for representative winter and summer periods, and separate scenario labels for outage start, duration, battery end-of-life, PV loss and equipment failure. Keep measured, manufacturer-sourced and assumed data distinguishable in your source register. Have an electrical engineer independently review any design derived from the analysis.

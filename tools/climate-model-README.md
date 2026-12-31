# House and greenhouse climate screening model

Run with Python 3.10+ and the standard library only. Each zone must be simulated separately with its own parameters:

```bash
python tools/climate_simulator.py --self-test
python tools/climate_simulator.py tools/data/climate-sample.csv --zone house --interval-hours 6
python tools/climate_simulator.py tools/data/climate-sample.csv --zone greenhouse --interval-hours 6 --volume-m3 180 --thermal-mass-kwh-per-k 4 --envelope-ua-w-k 260 --ventilation-ach 1.5 --heating-setpoint-c 8 --cooling-setpoint-c 28 --rh-upper-limit-pct 80
```

One CSV row is one equal-duration interval. Required fields: `timestamp,zone,outdoor_temp_c,outdoor_rh_pct,solar_gain_kwh,internal_gain_kwh,moisture_generation_kg_h`. For a house, solar gain is the net transmitted gain after glazing/shading and moisture generation is occupant/process moisture. For a greenhouse, solar gain is the transmitted solar energy after glazing and shading; moisture generation includes crop transpiration and wet-surface/soil evaporation. These inputs must be measured or justified for each zone.

The model uses a lumped thermal-mass/UA balance, ventilation sensible exchange, bounded heating/cooling capacity, approximate moisture-ratio exchange, dehumidification capacity and a simplified dew-point/surface-temperature condensation flag. Run separate simulations with zone-appropriate parameters; do not compare zones under one shared parameter set.

This is a transparent screening model, not an EnergyPlus/ASHRAE-compliant building simulation, HVAC sizing method, ventilation design, mold prediction or comfort certification. It omits multi-zone coupling, thermal bridges, solar geometry, shading schedules, glazing dynamics, infiltration uncertainty, latent HVAC loads, occupant behavior, detailed weather, plant evapotranspiration dynamics and controls latency. Greenhouse crop limits and animal welfare conditions need separate expert review; this model does not authorize animal housing.

Use measured indoor/outdoor data and calibrated envelope/HVAC inputs before interpreting results. Have qualified building-services professionals review any design.

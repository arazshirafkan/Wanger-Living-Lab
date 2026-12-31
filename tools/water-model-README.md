# Water balance model

Run with Python 3.10+ and the standard library only:

```bash
python tools/water_balance_simulator.py --self-test
python tools/water_balance_simulator.py tools/data/water-sample.csv --roof-area-m2 120 --tank-capacity-l 3000
```

One CSV row is one day. Required columns: `date,rainfall_mm,rain_event_id,nonpotable_demand_l,potable_demand_l,aquaponics_makeup_l`. A rainfall event ID is reused across consecutive days of the same event so first-flush diversion is applied once per event. The model uses 1 mm rain × 1 m² catchment = 1 litre before runoff coefficient and first flush.

Rain tank storage serves only the non-potable demand. Potable demand is reported, never supplied by this tank. Aquaponics makeup is reported as a separate process stream and is not mixed with harvested rain in this model. Optional mains backup covers residual non-potable demand but is separately reported.

This is a screening water balance only. It does not model water quality, treatment, pressure, plumbing, backflow, fire-water, greywater legality, evaporation, tank sediment, drought restrictions or water rights. It is not a drinking-water safety or plumbing design. Use site rainfall records, actual catchment geometry and measured demand; obtain local professional and authority review.

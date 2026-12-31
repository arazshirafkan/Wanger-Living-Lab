# Lifecycle Cost Model — Method and Data Contract
Status: PROPOSED — no site budget or equipment selection approved.

## Purpose
Make capital cost, cash operating cost, household labor, paid labor, replacement and disposal visible over a chosen horizon. The model rejects blank numeric fields: unknown is not silently treated as zero.

## Input
`tools/data/lifecycle-cost-sample.csv` is a synthetic schema fixture. Each asset row requires:
- quantity and per-unit capital/installation cost;
- annual energy, consumables, service, paid labor and insurance;
- household labor hours and an explicit imputed hourly value;
- whole-year replacement interval, replacement cost and disposal cost;
- currency, evidence status and evidence reference.

All assets in one run must use one currency. Numeric zero means a known zero; blank means unknown and is rejected. Evidence status is measured, quoted, manufacturer, assumption or synthetic. Measured/quoted/manufacturer values require a traceable reference.

## Calculations
- Initial capital = quantity × (purchase + installation).
- Annual cash OPEX = energy + consumables + service + paid labor + insurance.
- Household labor economic cost = household hours × imputed hourly value, shown separately from cash expense.
- Annualized replacement reserve = replacement cost ÷ whole-year replacement interval. This is a planning metric, not an additional cashflow.
- Cashflows include initial capital, inflated annual operating cost, replacement and disposal events at the stated interval.
- NPV discounts nominal cashflows at the supplied nominal discount rate. The annual inflation assumption escalates recurring and future replacement/disposal costs.
- Sensitivity explores energy, service and replacement multipliers; it is not a probability distribution.

## Run
```bash
python tools/lifecycle_cost_simulator.py --self-test
python tools/lifecycle_cost_simulator.py tools/data/lifecycle-cost-sample.csv --horizon-years 20 --sensitivity
```

## Exclusions
Taxes, VAT treatment, financing, salvage value, insurance gaps, tariff time-of-use, demand charges, grant eligibility, emergency premiums, downtime, replacement lead-time risk, uncertainty distributions and jurisdiction-specific duties are not modeled unless separately added. Do not compare currencies without explicit FX date/source and conversion method.

## Real-world budget gate
Use supplier quotations, local tariffs, measured energy, service contracts, replacement intervals from manufacturer evidence, realistic household labor and contingency. Review at least low/base/high scenarios with both co-owners. No synthetic sample result is a budget, quote, investment decision or procurement authorization.

# Maintenance and lifecycle economics
Status: PROPOSED

## Core principle
The cheapest purchase is not necessarily the cheapest system. Include energy, consumables, labor, service contracts, downtime, replacement, disposal and failure consequences.

## Required record for each asset
Purpose; model and serial (private operational inventory); purchase date; warranty; supplier; manual; criticality; maintenance interval; consumables; spare parts; expected service life; replacement cost; safe isolation; responsible role.

## Maintenance tiers
Daily/weekly visual checks for living systems and safety-critical equipment; monthly functional checks and consumable review; quarterly alarm, backup and access review; annual professional inspection where required; lifecycle replacement planning based on condition and manufacturer guidance.

## Financial resilience
Maintain a realistic reserve for repairs, emergency service, animal care and equipment replacement. Do not design a system whose routine upkeep requires unpaid specialist labor from one family member.

## Metrics
Annual operating cost; maintenance hours; unplanned downtime; mean time to detect; mean time to recover; spare-part lead time; lifecycle cost per useful output.


## Care coverage and lifecycle cost screening

A weekly role-based screening model and six-month absence scenarios are maintained in `engineering/continuity/continuity-capacity-and-cost-model.md` and `operations/absence-coverage-scenarios.md`. The model is deliberately privacy-safe and uses abstract roles only. It must not be used as proof of real caregiver availability or legal guardianship.

Asset-level maintenance, spares, service alternatives and replacement reserves should be recorded in `engineering/maintenance/asset-lifecycle-and-spares-template.md` once actual equipment is selected. Include household labor, paid services, emergency response and replacement in lifecycle economics.


## Evidence-based lifecycle cost model

The new model at tools/lifecycle_cost_simulator.py separates cash operating expenditure from imputed household labor, includes initial capital, installation, replacement and disposal events, and makes inflation/discount assumptions explicit. Its input contract is documented in engineering/maintenance/lifecycle-cost-model-method.md. Unknown prices remain blank and are rejected rather than being silently counted as zero. The public sample is synthetic and must never be treated as a project budget.

Use engineering/maintenance/operating-cost-budget-template.md to collect local evidence for utilities, water, animal care, consumables, paid care, specialist maintenance, insurance, emergency repairs and replacement reserves. Include realistic contingency and do not assume one partner provides unlimited unpaid labor.

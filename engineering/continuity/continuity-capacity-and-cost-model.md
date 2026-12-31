# Continuity Capacity, Care Coverage and Operating-Cost Model
Status: PROPOSED · Role-based placeholders only · No staffing or legal arrangement confirmed.

## Purpose
The care coverage simulator makes hidden human workload visible. It includes recurring child-supervision, animal observation, food/household, greenhouse and maintenance tasks and evaluates parent A absent, parent B absent, and both parents absent. It is not a roster, legal guardianship instrument, childcare plan, veterinary plan, staffing contract or proof of 24/7 coverage.

## Privacy and role model
Only abstract role labels are stored in this public repository: parent_a, parent_b, trusted_guardian, care_provider, maintenance_contractor and qualified_technician. Do not add names, phone numbers, addresses, exact absence dates, children's details, medical information, access instructions or actual caregiver schedules. Real rosters and contact details belong in a private, access-controlled operational plan.

The task CSV specifies weekly hours, primary/backup roles, service hourly cost, criticality and whether a responsible guardian is required. A separate scenario-specific role-capacity CSV supplies shared weekly capacity for each abstract role; capacity is consumed across tasks in critical/high/normal priority order, with task ID as a deterministic tie-breaker. This prevents the same role's weekly hours from being counted independently for every task. Capacity values are still synthetic placeholders until confirmed privately. The model does not solve concurrent scheduling, overnight coverage, leave, fatigue, rest periods or day-by-day availability; weekly totals can still overstate practical coverage.

## Non-negotiable child and dependent-person safeguard
A task marked guardian_required=1 cannot be satisfied by an external contractor. At least one parent or an explicitly available trusted_guardian role must be present in the scenario. The role label does not establish legal eligibility or formal appointment. Legal arrangements must be determined under the eventual jurisdiction with qualified advice. A delivery/read receipt is not acceptance of responsibility.

## Absence scenarios
- parent_a_absent: parent B and designated backup roles remain candidates.
- parent_b_absent: parent A and designated backup roles remain candidates.
- both_parents_absent: only trusted guardian and contracted care/maintenance roles are candidates.

For a six-month absence, the weekly model is a capacity baseline only. A 26-week cost proxy is provided; add travel, emergency, onboarding, leave cover, service minimums, seasonal peaks, replacement parts and contingency. Do not assume the same person can sustainably provide every hour every week. Add daily/overnight coverage, holidays, illness, simultaneous emergencies and handover overlap before operational approval.

## Interpreting outputs
uncovered_hours_week identifies workload with no modeled coverage. critical_uncovered_hours_week isolates uncovered critical tasks. guardian_coverage_gaps identifies child/dependent tasks without a guardian role. estimated_external_cost_week is a simple hours-times-rate estimate and excludes taxes, travel, minimum callout, contract overhead, inflation and emergency premiums. A zero uncovered result is not proof of actual availability or safe coverage.

## Operating and lifecycle budget
Maintain separate budgets for energy/utilities; water treatment/testing; consumables; animal feed and veterinary care; greenhouse and aquaponics maintenance; equipment service; insurance and legal/professional reviews; caregiver/contractor hours; emergency response; spare parts; replacement reserve; and disposal. Include owner labor as a cost, even if unpaid. Do not make routine operation dependent on unpaid specialist labor from one partner.

## Validation gates
1. Confirm task inventory and hours with both co-owners.
2. Confirm role capacity and availability privately with each responsible adult/provider.
3. Review guardian requirements and legal arrangements with qualified local professionals.
4. Add animal-specific daily observation and emergency response reviewed by a veterinarian/competent keeper.
5. Add maintenance tasks and supplier/service lead times from actual assets.
6. Run tabletop handovers and confirm explicit acceptance by receiving adults.
7. Reconcile weekly costs with actual quotes and realistic contingency.
8. Re-run after any change in occupancy, animals, systems, care needs or provider availability.

Human care, professional competence and legal responsibility cannot be automated away.

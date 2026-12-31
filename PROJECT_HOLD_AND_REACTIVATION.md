# Project Holding State and Reactivation Gate

**Status:** ON HOLD — SITE ACQUISITION  
**Recorded:** 2026-12-31  
**Applies to:** Wanger Living Lab  
**Decision type:** Project lifecycle / scope-control decision  
**Approval state:** Recorded as the owner's current instruction to pause active development until a property is selected.

## 1. Decision

The current documentation, requirements, screening tools and software validation work are considered sufficient for a controlled pause. The project is now in **ON HOLD — SITE ACQUISITION** status.

Until a property is selected, no routine feature expansion, detailed engineering design, hardware selection, procurement, construction planning tied to a specific site, or physical installation is required. The repository remains maintained as the source of project knowledge and evidence.

This is a pause in active development, not a claim that the home is construction-ready, safe for operation, fully designed, or technically validated in the field.

## 2. What is complete enough to preserve

- Project vision, charter, principles, scope boundaries and document governance.
- Initial system architecture, requirements baseline (SRS-001 v0.4.0) and requirements traceability.
- Initial hazard/FMEA, common-cause dependency analysis, outage response matrix and failure-drill catalogue.
- Water and climate screening models and energy resilience/data-quality tools.
- Care coverage and time-window scheduling validation tools, plus continuity and handover documentation.
- Lifecycle cost screening model and operating-cost templates.
- Automated software validation workflow, with the latest recorded run passing at the recorded commit.

These are documentation and software deliverables. They do not constitute site validation, professional design approval, legal confirmation, commissioning, or proof of real-world safety.

## 3. Work explicitly deferred until a property is selected

1. Site survey: jurisdiction, planning constraints, geology, soil, slope, flood/fire exposure, climate, access and utilities.
2. Measured resource baseline: electrical loads, grid reliability, solar exposure, water sources, rainfall, drainage and wastewater constraints.
3. Site-specific architectural, structural, civil, electrical, mechanical, fire and water-system design by appropriately qualified professionals.
4. Real equipment schedule, vendor-neutral specifications, lifecycle replacement plan, quotations and approved budget.
5. Site-calibrated energy, water and climate models, including uncertainty and sensitivity analysis.
6. Legally reviewed care/guardianship arrangements and a privately maintained, accepted caregiver roster with backup and respite coverage.
7. Animal welfare plans reviewed with competent providers and veterinary support.
8. Bench tests, integrated pilot, installation, commissioning, resident/caregiver training and operational acceptance.

## 4. What may happen while on hold

Permitted without changing the hold status:
- Correct documentation errors and software defects.
- Maintain dependencies and CI where necessary for reproducibility or security.
- Record genuinely useful research with sources, uncertainty and applicability limits.
- Add a decision record when a material assumption changes.
- Preserve synthetic examples clearly labelled as synthetic.
- Review the repository for accidental private information.

Avoid speculative feature growth, premature product selection and repeated redesign without new evidence. No private family, health, precise location, access, identity or security details belong in this public repository.

## 5. Reactivation gate

The project may leave this hold only after the owner explicitly requests reactivation and the following minimum inputs are available:

- A selected property or a sufficiently defined shortlist for comparative feasibility.
- Country, local jurisdiction and relevant planning/building constraints.
- Available survey and utility information, with gaps clearly identified.
- An initial budget range and funding constraints approved by the owner.
- Agreement on who will participate in site and professional reviews.

Reactivation does not authorize purchases or construction. It authorizes the next evidence-gathering and site-feasibility stage only. Procurement, paid services, external hosting, DNS changes, construction and installation continue to require separate explicit written approval.

## 6. First work after reactivation

1. Create a site evidence register and list missing surveys/records.
2. Run a site suitability and fatal-flaw review before detailed design.
3. Update assumptions, hazards, requirements and the RTM against the actual site.
4. Replace synthetic model inputs only with sourced or measured data, retaining provenance and uncertainty.
5. Obtain independent professional review for safety-critical disciplines.
6. Re-estimate lifecycle cost and operating burden before any procurement decision.

## 7. Status language

Use these terms consistently:
- **ON HOLD — SITE ACQUISITION:** active development paused pending property selection.
- **SITE FEASIBILITY:** evidence gathering and site-specific feasibility after explicit reactivation.
- **SITE DESIGN:** coordinated professional design after feasibility gates.
- **PILOT / CONSTRUCTION / COMMISSIONING / OPERATIONS:** separate later stages, each with its own approvals and evidence.

## 8. Current limitations

No property has been selected. No site measurements, verified caregiver commitments, jurisdictional legal review, vendor quotations, approved construction budget, physical prototype tests, professional sign-offs or commissioning evidence are recorded here. All relevant outputs remain screening-level until those dependencies are resolved.

**Governing principle:** A home must protect the life inside it, not depend on the person who built it.

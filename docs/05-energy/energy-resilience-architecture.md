# Energy Resilience Architecture
Status: PROPOSED · Conceptual architecture only · 2026-12-31

## 1. Objective
Design an economical, safe energy system that prioritizes people and essential services, can operate through defined grid interruptions, and does not rely on optimistic battery or solar assumptions. This document does not select products, size equipment or authorize electrical work.

## 2. Design principles
- Reduce demand before sizing generation and storage.
- Passive building performance first: orientation, insulation, airtightness, shading, thermal mass and efficient equipment.
- Keep life-safety systems and equipment-level protective functions independent of general-purpose automation.
- Separate critical and deferrable circuits.
- Define safe states for loss of grid, inverter, battery, generator, controller and communications.
- Use qualified professionals for electrical design, battery/fire safety, earthing, grid connection, transfer switching and commissioning.
- Grid-connected resilience is not the same as off-grid autonomy. Do not promise either until modeled and tested.

## 3. Conceptual power architecture
Potential future arrangement, subject to site and professional design:

Utility grid <-> approved metering/protection/grid interface <-> hybrid inverter or approved power-conversion architecture <-> battery storage and critical-load distribution.
PV array -> approved DC isolation/protection -> inverter/charge controller.
Optional generator -> professionally designed transfer interface and protected input, only if justified by outage duration, fuel logistics, noise, emissions, maintenance and local rules.
Critical-load board -> selected Tier 0/Tier 1 circuits.
Noncritical board -> Tier 2/Tier 3 circuits, shed or deferred during constrained operation.
Independent certified life-safety devices retain their own required power sources and protection.

This is a block concept, not a wiring diagram. Do not use it to wire equipment or connect a generator.

## 4. Load priority tiers
Tier 0 — Life safety: required fire/CO detection and alarms, emergency lighting or other legally required safety loads. These may have independent certified batteries and must not be assumed to rely on the house battery.
Tier 1 — Critical continuity: essential communications, selected refrigeration, necessary water supply, medical-support loads if any are later specified, essential controls, and life-support for animals only if the household elects to maintain animals and the welfare plan requires it.
Tier 2 — Essential comfort: normal lighting, ordinary refrigeration, selected outlets, basic ventilation and minimum heating/cooling required to protect occupants or property.
Tier 3 — Deferrable: EV charging, discretionary cooking loads, laundry, workshop tools, decorative lighting, nonessential pumps, optional compute/AI workloads and discretionary greenhouse loads.
Classification must be reviewed per actual equipment and consequence. Heating/cooling may be Tier 1 in extreme climate; the tier is not fixed by device category.

## 5. Control and protection layers
A. Passive demand reduction: building envelope, shading, efficient appliances, thermal zoning.
B. Independent protection: certified protective devices, equipment interlocks and local alarms.
C. Power conversion and storage: professionally selected inverter, battery, BMS, disconnects and protection.
D. Critical distribution: physically identified circuits and approved transfer/islanding behavior.
E. Energy management: local monitoring and deterministic load shedding; AI may advise but never be the sole safety controller.
F. Human operations: printed outage instructions, authorized manual controls, professional service contacts and safe relocation/backup plans.

## 6. Operating states
GRID-NORMAL: normal operation, battery managed within manufacturer-approved operating window.
GRID-OUTAGE: approved islanding/backup mode; verify critical loads only.
LOW-RESERVE: defer Tier 3, then selected Tier 2 loads according to a preapproved schedule.
BACKUP-FAULT: do not assume battery or generator is available; alert human and move to fallback.
RECOVERY: after grid return, verify equipment and alarms before restoring deferred loads.
MAINTENANCE: isolate affected equipment through approved procedures; no improvised bypass.

## 7. Sizing methodology — required inputs
1. Load inventory: device, quantity, rated power, measured power, duty cycle, operating hours, daily energy, startup surge, power factor where relevant, tier, seasonal use and whether simultaneous.
2. Time series: ideally 15-minute or finer measurements over representative weeks and seasons; distinguish weekday/weekend and occupancy variation.
3. Critical autonomy target: hours/days by load and credible human response time.
4. Solar resource: location-specific seasonal irradiance, roof/ground orientation, tilt, shading, temperature, snow/dust and maintenance access.
5. Battery: usable energy, allowed depth of discharge, round-trip efficiency, temperature limits, aging/degradation, reserve and replacement assumptions.
6. Inverter: continuous power, surge rating and duration, phase, power quality, motor starting and compatibility.
7. Site: grid quality, outage history, utility export/import limits, fire access, ventilation, flood risk and equipment location.
8. Economics: capital, replacement, maintenance, fuel, tariffs, incentives where applicable and disposal/recycling.

## 8. First-order calculation framework
Daily energy for a load:
E_load (kWh/day) = P_measured (W) × hours/day × quantity ÷ 1000.
For cycling equipment, use measured duty-cycle energy rather than nameplate power multiplied by 24 hours.

Critical daily energy:
E_critical = sum of the daily kWh for loads actually retained in the selected outage mode.

First-order battery nominal energy:
B_nominal (kWh) >= E_critical × autonomy_days ÷ (usable_DoD × discharge_efficiency × temperature_factor × end_of_life_factor) + explicitly justified reserve.
All factors must be sourced from the selected battery's technical data and design conditions. This simplified expression is a screening calculation; professional design must account for power limits, charge/discharge rates, BMS limits, aging, temperature, standby loads and code requirements.

First-order PV array estimate:
PV_kWp ≈ daily_energy_to_generate (kWh/day) ÷ (site_peak_sun_hours × performance_ratio).
Use monthly/seasonal yield modeling, not annual average alone. Include inverter clipping, shading, temperature, orientation, soiling and periods of low irradiance. PV capacity does not guarantee backup autonomy during a prolonged dark period.

Inverter continuous rating:
At minimum, meet the maximum credible simultaneous load after approved load shedding, with required engineering margin and power-quality constraints.
Surge rating:
Must accommodate verified motor/compressor startup and transient loads for the required duration. Do not infer this from a device's average wattage.

Generator sizing, if considered:
Based on critical load, starting surge, altitude/temperature derating, fuel storage/rotation, maintenance, noise/emissions, safe exhaust location, transfer equipment and local law. It is not a default requirement.

## 9. Resilience and common-cause analysis
Review whether one event can disable both normal and backup supply: plant-room flooding, fire, heat, physical impact, shared switchgear, shared network/control, common fuel supply, inaccessible equipment, or one maintenance error. Separate critical components where justified. A second battery or inverter does not create redundancy if both share a single unsafe point of failure.

## 10. Measurement and acceptance
Record energy by tier, peak demand, outage-mode demand, state of charge, usable capacity, conversion losses, PV yield, time spent below reserve, alarm delivery and actual autonomy under controlled commissioning conditions. Acceptance criteria must be derived from requirements and verified by a qualified professional. Do not test by intentionally disconnecting life-safety circuits or exposing occupants/animals to loss of power.

## 11. What is deliberately not decided
No battery chemistry, brand, voltage, inverter model, PV size, generator, wiring topology, installation location or autonomy promise is selected. No equipment purchases are authorized. These depend on site, jurisdiction, measured loads, outage data, climate, budget and professional review.

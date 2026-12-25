# Categorized Economic Task Index & AI Assignability Matrix

A structured 50-task index spanning a politically autonomous UK-archetype economy (with multi-region AI trade), organized by our **4 operational archetypes** (`COORD`, `OPS`, `BUILD`, `MRO`). Machine-readable source of truth: [task_index.json](../data/task_index.json).

---

## AI Assignability Tier Rubric

| Tier | Label | Definition |
| :--- | :--- | :--- |
| **T1** | **Fully Assignable Now (SOTA)** | Existing automation + current AI can run end-to-end with near-zero human loop (~90–98%). |
| **T2** | **Assignable w/ Engineering (Near-Term)** | Feasible with current AI paradigms + standardized hardware/APIs/regulation (~70–88%). |
| **T3** | **Partially Assignable (Human-in-the-Loop)** | AI assists planning/control, but dexterity, edge cases, or liability still require humans (~30–65%). |
| **T4** | **Hard Impediment (Non-Assignable Now)** | Blocked by unstructured physical improvisation, ultra-precision MRO, fragile human care, or sovereign legitimacy (~10–20%). |

Each task also records two simulation parameters:
- **SOTA Coverage (`SOTA`)**: Realistic AI-assignable share *today* on legacy human-designed infrastructure.
- **Modular Redesign Ceiling (`Mod`)**: Realistic ceiling *if* hardware, grids, vehicles, and buildings are redesigned for robotic swap-out & standardization (rather than forcing humanoids into legacy spaces).

---

## Summary Profile Across Archetypes (50 Tasks)

| Archetype | Tasks | T1 | T2 | T3 | T4 | Avg SOTA AI Coverage | Avg Modular Redesign Ceiling |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`COORD`** (Cognitive, Markets, Trade, Gov) | 14 | 6 | 5 | 2 | 1 | **81.3%** | **90.1%** |
| **`OPS`** (Steady-State Physical Ops) | 14 | 8 | 3 | 3 | 0 | **81.1%** | **94.7%** |
| **`BUILD`** (Construction, Install, Care) | 10 | 0 | 3 | 4 | 3 | **45.2%** | **73.6%** |
| **`MRO`** (Maintenance, Repair, Recovery) | 12 | 3 | 2 | 1 | 6 | **47.4%** | **75.5%** |
| **Total Economy Index** | **50** | **17** | **13** | **10** | **10** | **65.9%** | **84.6%** |

> **Key Takeaway for Simulation 1**: Even before running the math, the asymmetry is stark—**`COORD` (81%) and `OPS` (81%)** are overwhelmingly T1/T2, while **`MRO` holds 6 of the 10 T4 hard impediments**, almost all rated `critical` (grid storm repair, water mains, heavy field repair, ultra-precision fab/turbine MRO, black-swan recovery).

---

## 1. `COORD` — Cognitive Coordination, Planning, Finance, Governance & Trade (14 Tasks)

| ID | SIC | Task | Tier | SOTA | Mod | Criticality | Primary Impediment |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| `COORD-01` | D | Wholesale energy dispatch & dynamic grid market bidding | T1 | 98% | 99% | Critical | Regulatory sign-off on autonomous black-start overrides |
| `COORD-02` | G, H | Multi-modal freight routing, port slot scheduling & inventory | T1 | 97% | 99% | Critical | Legacy fragmented carrier APIs |
| `COORD-03` | EXT, K | Inter-regional AI trade protocol negotiation, pricing & settlement | T1 | 95% | 99% | Critical | Cross-sovereign settlement unit & geopolitical overrides |
| `COORD-04` | K | Financial clearing, payments, market-making & underwriting | T1 | 98% | 99% | High | Systemic flash-crash governance & legal liability |
| `COORD-05` | M, O | Accounting, taxation, regulatory compliance & audit | T1 | 95% | 99% | High | Ambiguous legacy statutory law & legal sign-off |
| `COORD-06` | J | Software engineering, cloud infrastructure ops & cyber defense | T1 | 92% | 98% | Critical | Novel adversarial zero-days & architectural goal spec |
| `COORD-07` | C,G,M,N | Enterprise procurement, B2B contracting & disruption rerouting | T2 | 88% | 98% | High | Non-standardized legacy contracts & AI legal personhood |
| `COORD-08` | C, M | Industrial design, CAD/EDA chip layout & digital-twin R&D | T2 | 85% | 95% | High | Sim-to-real validation gap requiring physical prototypes |
| `COORD-09` | Q | Medical diagnostics, imaging triage & treatment planning | T2 | 85% | 95% | High | Clinical liability, rare comorbidities & patient trust |
| `COORD-10` | P | Personalized curriculum delivery, tutoring & assessment | T2 | 85% | 92% | Medium | Child supervision, socialization & motivational coaching |
| `COORD-11` | O, H | Customs inspection orchestration & physical-oracle cargo checks | T2 | 80% | 94% | High | Physical smuggling evasion & non-standard packaging |
| `COORD-12` | O, K | Central banking, macro stabilization & fiscal allocation | T3 | 65% | 80% | Critical | Value trade-offs (inflation vs distribution) & legitimacy |
| `COORD-13` | M, P | Frontier scientific discovery & experimental research design | T3 | 55% | 80% | Medium | Paradigm-shift intuition & physical experimental grounding |
| `COORD-14` | O | Constitutional governance, judiciary & geopolitical diplomacy | T4 | 20% | 35% | Critical | Sovereign legitimacy, human value alignment & accountability |

---

## 2. `OPS` — Steady-State Physical & Production Operations (14 Tasks)

| ID | SIC | Task | Tier | SOTA | Mod | Criticality | Primary Impediment |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| `OPS-01` | D | Power generation control (renewables, gas, nuclear) normal ODD | T1 | 97% | 99% | Critical | Nuclear human-in-the-loop mandates & rare transients |
| `OPS-02` | E | Water purification, pumping & wastewater plant operation | T1 | 96% | 99% | Critical | Unusual contamination spikes & physical sensor fouling |
| `OPS-03` | G, H | Warehouse picking/packing, sorting & AS/RS fulfillment | T1 | 92% | 98% | High | Deformable, fragile, or odd-shaped SKUs |
| `OPS-04` | H | Container port crane loading/unloading & yard drayage | T1 | 93% | 99% | Critical | Manual twist-locks on legacy vessels & high-wind edge cases |
| `OPS-05` | H | Rail/metro transit & structured highway freight haulage | T2 | 88% | 97% | Critical | Mixed legacy traffic, severe weather & level crossings |
| `OPS-06` | H | Maritime cargo vessel & commercial aviation navigation | T2 | 85% | 96% | High | International maritime/ICAO law & emergency command |
| `OPS-07` | B | Open-pit mining haulage, drilling & bulk ore processing | T1 | 92% | 97% | High | Unstable slopes, blasting debris & underground complexity |
| `OPS-08` | A | Broad-acre arable farming (tillage, seeding, spraying, grain) | T1 | 90% | 97% | Critical | Bogged machines in wet soils & irregular field boundaries |
| `OPS-09` | A | Controlled-environment greenhouses & robotic milking/feeding | T1 | 93% | 98% | High | Animal health/birthing exceptions & pest outbreaks |
| `OPS-10` | C | High-volume structured manufacturing (fabs, CNC, welding) | T1 | 95% | 99% | Critical | Line changeovers & micro-defect root-cause handling |
| `OPS-11` | A | Delicate/unstructured harvesting (soft fruit, orchards, fishing) | T3 | 45% | 80% | Medium | Tactile bruising sensitivity, occlusion & open-ocean seas |
| `OPS-12` | G, H | Unstructured urban last-mile delivery (stairs, gates) | T3 | 55% | 90% | Medium | Legacy terraced architecture, vandalism & weather |
| `OPS-13` | C | High-mix / flexible-material assembly (wire harnesses, textiles) | T3 | 45% | 85% | High | Deformable-object physics (solvable via rigid busbar redesign) |
| `OPS-14` | I, G | Commercial kitchen prep, hospitality & retail shelf stocking | T2 | 70% | 92% | Low | Crowded legacy venues & preference for human warmth |

---

## 3. `BUILD` — Physical Construction, Deployment, Installation & Direct Care (10 Tasks)

| ID | SIC | Task | Tier | SOTA | Mod | Criticality | Primary Impediment |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| `BUILD-01` | F | Bulk earthmoving, site grading & tunnel boring | T2 | 82% | 93% | High | Unmapped underground utilities & unexpected rock/water |
| `BUILD-02` | C, F | Factory-prefabricated modular buildings & civil components | T2 | 85% | 96% | High | Fragmented planning codes & bespoke architectural demands |
| `BUILD-03` | D, F, J | Standardized greenfield solar, wind & modular data centers | T2 | 70% | 92% | Critical | High-voltage terminations, offshore wind & rough terrain |
| `BUILD-04` | F | General multi-trade greenfield construction | T3 | 40% | 82% | High | Multi-trade coordination on cluttered, weather-exposed sites |
| `BUILD-05` | E, F, J | Underground civil works in dense legacy cities | T3 | 30% | 70% | Critical | Centuries-old tangled unmapped utilities & tight trenches |
| `BUILD-06` | F | Legacy building retrofitting (plumbing, wiring, HVAC, masonry) | T4 | 15% | 40% | Medium | Extreme heterogeneity of aging housing stock & tight spaces |
| `BUILD-07` | C, M | Physical wet-lab experimentation & custom hardware prototyping | T3 | 50% | 85% | High | Bespoke apparatus setup & non-standard material handling |
| `BUILD-08` | Q | Routine physical healthcare (dispensing, phlebotomy, surgical assist) | T3 | 45% | 78% | High | Anatomical variation, force-safety cert & patient consent |
| `BUILD-09` | Q, T | Hands-on eldercare, childcare, nursing & emergency trauma | T4 | 15% | 45% | High | Fragile human contact safety, distress & emotional care |
| `BUILD-10` | O | Physical policing, firefighting, rescue & territorial defense | T4 | 20% | 55% | Critical | Adversarial human environments, rules of engagement & rubble |

---

## 4. `MRO` — Maintenance, Repair, Overhaul & Exception Recovery (12 Tasks)

| ID | SIC | Task | Tier | SOTA | Mod | Criticality | Primary Impediment |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| `MRO-01` | J | Software patching, cloud failover & cyber incident recovery | T1 | 95% | 99% | Critical | Cascading state corruption & firmware bricking |
| `MRO-02` | Cross | Predictive fault diagnostics, telemetry & spare-parts ordering | T1 | 96% | 99% | Critical | Uninstrumented legacy machinery lacking sensors |
| `MRO-03` | D,E,F,H | Drone/crawler visual & thermal inspection of infra & hulls | T1 | 90% | 98% | High | Occluded internal cracks & severe weather windows |
| `MRO-04` | J, C, H | Modular hot-swap replacement (racks, batteries, robot modules) | T2 | 78% | 96% | Critical | Legacy manual fasteners (solvable via blind-mate cartridges) |
| `MRO-05` | G, H | Routine scheduled fleet servicing (charging, fluids, tires) | T2 | 72% | 94% | High | Non-standard vehicle models & corroded fasteners |
| `MRO-06` | C | Factory-floor jam clearing, recalibration & tooling changeover | T3 | 50% | 85% | Critical | Bent/sheared parts wedged inside tight machinery |
| `MRO-07` | A, B, F | Heavy industrial & agricultural field repair (hydraulics, welding) | T4 | 15% | 65% | Critical | Mud, rust, seized bolts, force-sensitive disassembly |
| `MRO-08` | D | High-voltage grid & substation storm repair + physical black-start | T4 | 18% | 65% | Critical | Gale weather, fallen trees, live HV splicing & rigging |
| `MRO-09` | E | Legacy municipal water/sewer burst repair & plant unjamming | T4 | 15% | 55% | Critical | Flooded trenches, Victorian iron pipes & debris jams |
| `MRO-10` | C, D, H | Ultra-precision capital-equipment MRO (EUV, turbines, nuclear) | T4 | 12% | 50% | Critical | Sub-micron alignment & bespoke failure modes |
| `MRO-11` | H | Maritime/aviation unscheduled mechanical & hull/airframe repair | T4 | 18% | 60% | High | Confined engine rooms at sea & airworthiness certification |
| `MRO-12` | Cross | Novel black-swan multi-system physical failure recovery | T4 | 10% | 40% | Critical | Out-of-distribution physical novelty beyond training data |

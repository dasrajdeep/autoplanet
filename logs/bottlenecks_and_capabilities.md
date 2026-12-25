# AI Economic Autonomy: State of the Art vs. Impediments

A living ledger updated as we analyze sectors, run simulations, and test hypotheses.

## 1. Analytical Layers (Initial Scaffold)

| Layer | Representative Tasks | State of the Art (To Explore) | Key Impediments to Full Autonomy (To Explore) | Simulation Candidate? |
| :--- | :--- | :--- | :--- | :--- |
| **Energy & Utilities** | Generation, grid balancing, field maintenance | Automated dispatch, predictive maintenance | Physical line/substation repair in unstructured weather/terrain; black-start | Yes (grid + maintenance shock model) |
| **Raw Materials & Agriculture** | Mining, forestry, farming, water | Autonomous haul trucks, precision ag | Complex geology, equipment field repair, biological/weather edge cases | Yes (resource extraction loop) |
| **Manufacturing & Hardware Closure** | Fabs, assembly, robotics production | High-volume structured automation | Closing the self-replication loop (fabs, precision optics, micro-assembly, tooling) | Yes (input-output / Leontief closure model) |
| **Logistics & Infrastructure** | Freight, warehousing, roads, ports | Warehouse AMRs, highway autonomy | Last-mile unstructured terrain, civil engineering/maintenance, port exceptions | Yes (supply network flow) |
| **Knowledge, R&D & Coordination** | Engineering, science, markets, allocation | Frontier LLMs, coding agents, optimization | Physical experiment execution, grounding in novel reality, objective specification | Yes (multi-agent market/planner sim) |
| **Governance, Law & Demand** | Regulation, liability, consumption/utility | Rule-checking, smart contracts | Legal personhood, accountability, defining "demand" without human wages/preferences | Yes (macro circular-flow sim) |

*Entries will be refined with evidence, quantitative estimates, and simulation references as the thought experiment progresses.*

## 2. Structural & Macro-Economic Insights Logged

- **[Step 001] Sovereignty vs. Autarky**: An autonomously governed region (e.g., UK) still relies on global supply chains (semiconductors, energy, ~40% food, raw minerals). Full economic autonomy must explicitly specify whether the boundary is *regional-open* (trading AI services/IP for physical imports) or *closed-autarkic* (full domestic material closure).
- **[Step 001] Value vs. Bottleneck Asymmetry**: In a UK-like economy (~80% services), digital AI can address a large share of nominal GDP, yet the ~20% physical/utility/infrastructure/care layer forms a non-substitutable Leontief floor.
- **[Step 001] Market-Mechanism Coupling**: Replacing humans does not only automate production within industries (SIC A–T); it directly disrupts the **Labor Market**, **Consumer Demand Markets**, **Tax/Public Finance**, and **Legal Liability/Ownership** structures.
- **[Step 002] World Premise Locked — Open Politically Autonomous AI Regions**: Regions are politically sovereign and trade with other AI-driven regions via a standardized trade protocol. Comparative advantage shifts from *labor cost* to *natural endowments, energy, installed capital (fabs/ports/grids), and protocol trust*.
- **[Step 002] Inter-Regional Trade Impediments**: Digital negotiation/clearing is easily AI-automated, but (a) choosing a post-wage **settlement unit** (fiat vs. energy/compute/clearing credits) and (b) solving the **physical oracle & geopolitical enforcement** problem (verifying physical shipments, handling blockades/export controls) remain major bottlenecks.
- **[Step 002] The 4-Task Asymmetry (`OPS`, `COORD`, `BUILD`, `MRO`)**: Historical automation + AI augmentation reaches ~90–99% feasibility in **Steady-State Operations (`OPS`)** and **Cognitive Coordination (`COORD`)**, but hits a hard physical wall in **Unstructured Build/Retrofits (`BUILD`)** and **Maintenance, Repair & Exception Recovery (`MRO`)**. Legacy human-designed infrastructure (e.g., Victorian pipes, varied housing, tight engine bays) compounds this wall unless redesigned for modular robotic swap-out.
- **[Step 003] Quantified 50-Task Baseline (`data/task_index.json`)**:
  - **Distribution**: `17 T1` (Fully SOTA), `13 T2` (Near-Term w/ Engineering), `10 T3` (Human-in-the-Loop), `10 T4` (Hard Impediment).
  - **Mean AI Coverage (Legacy SOTA → Modular Redesign Ceiling)**: `COORD` 81.3% → 90.1% | `OPS` 81.1% → 94.7% | `BUILD` 45.2% → 73.6% | `MRO` 47.4% → 75.5%.
  - **Concentrated Bottleneck**: 6 of the 10 `T4` tasks are physical `MRO` tasks (`MRO-07`..`MRO-12`), almost all infrastructure-critical (power grid storms, water mains, heavy field repair, ultra-precision capital equipment, black-swan recovery).
- **[Step 004] Simulation 1 Verified Findings (`simulations/sim01_mro_bottleneck`)**:
  - **The "Last 1% Cliff"**: Under targeted allocation, **90%+ GDP** is sustainable with **15% human workforce** (Legacy SOTA), **3%** (Modular Redesign), or **1%** (Frontier VLA). Going from **1% → 0% humans** causes collapse across *all* regimes (Day 58 / Day 287 / Day 982 to <50% GDP).
  - **Absorbing Fault Ratchet**: Any non-zero un-repairable `T4` fault fraction guarantees long-run decay at 0% humans unless either (a) physical repair reaches 100% closure or (b) automated **full-asset scrap-and-replace** outpaces un-repairable fault arrivals.
  - **Ranked Top-6 Impediments by Marginal GDP Impact**: `MRO-12` (black-swan cascading recovery) > `MRO-10` (EUV/turbine/nuclear precision MRO) > `MRO-08` (HV grid storm repair) > `MRO-11` (maritime/aviation repair) > `MRO-09` (legacy water bursts) > `MRO-07` (heavy field repair).
- **[Step 005] Simulation 2 Verified Findings (`simulations/sim02_scrap_and_replace`)**:
  - **Physical Bypass Exists (Greenfield Robot-Native)**: Clean-slate modular infrastructure (service tunnels, blind-mate e-houses, automated clearing) achieves a **10-year 0%-human steady state (`89.2%` Gross GDP)** *without* needing breakthrough generalist VLA robotics.
  - **Retrofitting Fails Slowly**: Legacy/retrofitted cities (`modular_redesign`) suffer **Corridor Saturation**—holding ~82% in Yr 1 but decaying to `55.3%` Gross / `24.9%` Net GDP by Yr 10 as abandoned legacy junctions fill urban corridors.
  - **The Economic Parity Wall ("The Scrap Tax")**: At empirical `~4×` replace-vs-repair cost ratios, 0%-human Greenfield Scrap-and-Replace burns **`43.9%` of GDP on CapEx** (`60.6%` Net GDP), whereas **`Modular + 3% Human Crew`** yields **`89.3%` Net GDP** (`18.4%` CapEx). Total autonomy is thus impeded not just by robotics, but by **capital efficiency**—until modular swap costs fall below `~2×` repair cost or VLA robots match human repair efficiency.
  - **Chokepoint vs. Aggregate Trade Fragility**: Aggregate import cuts are survivable if domestic factories cover generic modules, shifting geopolitical fragility specifically onto **zero-substitutability chokepoints** (leading-edge chips, rare earths, HV electrical steel).
- **[Step 007] Macro Demand & Purchasing-Power Impediments (`docs/macro_demand_purchasing_power.md`)**:
  - **Post-Labor Decoupling ("Machine-Only Equilibrium")**: Markets *can* clear without mass human consumers via B2B AI CapEx, elite luxury, and exports—creating a severe political/democratic legitimacy crisis in sovereign regions unless income is recycled.
  - **Hayekian Preference Blindness**: Pure AI central rationing eliminates subjective price discovery; citizens still need budget-constrained purchasing power to signal what mix of goods/services scarce energy and MRO bandwidth should produce.
  - **Capital-Flight Trap in Multi-Region AI Trade**: Funding UBI/dividends via mobile corporate/AI profit taxes triggers offshore compute migration; sustainable purchasing-power recycling must anchor on **immobile bases** (Land Value Tax, Energy/Grid/Spectrum rents, Destination VAT, or Sovereign Equity).
  - **Two-Speed Price Split**: AI deflates reproducible goods while citizen dividends bid up **fixed-supply bottlenecks** (urban land, prime housing, and the scarce 3% human MRO/care hours).
- **[Step 008] Sovereign Fiscal & Ownership Impediments (`docs/sovereign_funding_and_ownership.md`)**:
  - **Double Fiscal Squeeze**: 56.4% of UK HMRC receipts (Income Tax + NICs) are direct payroll taxes (75.7% incl. VAT), eroding just as fiscal throughput must rise from ~40% to ~50–60% of GDP.
  - **Open-Region Fiscal Laffer Ceiling (~35–40% GDP)**: Immobile bases (LVT, Energy/Grid tolls, Destination VAT) cannot alone replace the full 54% labor share without making domestic energy/compute uncompetitive—making **diversified Sovereign/Citizen Equity (UBE)** structurally necessary to capture flight-proof global AI capital returns.
  - **Transition Timing & Sovereign Debt Trap**: Starting from ~100% UK debt/GDP, acquiring multi-trillion equity stakes requires non-debt early capture (equity-for-grid/spectrum warrants, estate equity transfers) before gilt markets reprice sovereign solvency.
  - **3% Elite Brain-Drain Paradox**: Heavily taxing the scarce 3% human MRO technicians & stewards risks emigration to rival AI regions—directly triggering the Sim 1 MRO collapse cliff.
- **[Step 009] Simulation 3 Verified Findings (`simulations/sim03_macro_transition`)**:
  - **Only One Structurally Viable Macro Policy**: Across 5 tested fiscal/ownership regimes over a 15-year transition (`0% → 97%` automation), **only the Three-Layer Hybrid** (Immobile taxes + Early Global Citizen SWF + Municipal Commons) avoids both sovereign debt crisis and citizen impoverishment—lifting `Yr-15 GDP` to `149.7`, `97% Real Citizen Living Standard` to **`125.4`** (+25% vs 2026), and reducing Debt/GDP to `92.0%`.
  - **Failure Modes Quantified**: Laissez-Faire collapses `97% RCLS` to `26.8` + `208%` Debt/GDP; Naive 60% AI Profit Tax triggers catastrophic capital flight (`32%` capital left) & sovereign bankruptcy (`617%` Debt/GDP); Immobile Taxes Only stay solvent (`109%` Debt) but trap citizens at `60.0` RCLS; State Command lags rival AI regions (`GDP = 79.6`).
  - **Hard Institutional Blocker — The 3-Year Transition Timing Window**: Delaying non-debt Sovereign Equity seeding by just **3 years** drops `97% RCLS` from `125.4` to **`88.6`** (and delaying 6–12 years locks citizens into `51–71` RCLS).
  - **3% Crew Tax Laffer Peak**: Peaks at **30–35%** effective tax (vs 20% rival poaching rate); taxing above 45–70% triggers MRO brain drain and harms *both* GDP and the 97%'s living standard.
- **[Step 010] Scope Audit — Unmodeled Industry-Specific Impediments**:
  - **Sub-Sector Chokepoints (`SIC C`)**: Lumping Manufacturing hid zero-substitutability sub-chains (leading-edge semiconductors, pharma APIs, specialty steel/chemicals, defense hardware).
  - **Finance & Real Estate Balance Sheets (`SIC K, L`)**: Mortgages, pensions, insurance underwriting, and ~13.8% GDP Real Estate rents need dedicated modeling beyond aggregate gilt yields.
  - **Human-Authenticity / Preference Barrier (`SIC I, P, Q, R, S`)**: Even where AI is technically feasible, human demand for human teachers, clinicians, artists, athletes, and hospitality may preserve a voluntary human economy.
  - **Sovereign Security & Enforcement (`SIC O`)**: Deterrence, policing, courts, and physical protection of ports/cables are load-bearing prerequisites for both trade protocols and property rights.
- **[Step 013] Simulation 4 Verified Findings (`simulations/sim04_trade_chokepoints`)**:
  - **Zero-Substitutability Chokepoints Overturn Aggregate Trade Buffers**: 2-year single-chokepoint cutoffs hit JIT UK AI GDP sharply (`CHIPS` -37.2 pp, `APIS` -29.7 pp, `RARE_EARTH` -20.8 pp, `GOES` -17.2 pp).
  - **Scrap-and-Replace Geopolitical Fragility Trap**: Because 0%-human Greenfield Scrap-and-Replace burns **2.35× more physical modules/yr**, it collapses to **`17.8%` GDP in 10 months** under a `CHIPS` cutoff and **`4.5%` GDP** under a Dual-Region Flashpoint—proving human MRO technicians double as a strategic blockade shield.
  - **Reshoring Build-Lag Trap vs. Friendshoring + Circular Urban Recycling**: Unilateral domestic autarky costs `-7.5 pp` peacetime Net GDP and leaves the region exposed during 4.5–7 yr fab/rare-earth buildouts (`78.5%` trough), whereas **Friendshoring + Automated Urban Recycling + 12-mo Reserve** is the Pareto optimum (`86.5%` peace Net, `84.4%` Gross / `81.2%` Net trough).
  - **Trade Protocol Coupling to Fiscal Solvency**: A **Multilateral Energy/Compute Clearinghouse (ATP)** lifts crisis trough by `+7.7 pp` over Sovereign Fiat/FX (`84.4%` vs `76.7%`) and raises Destination Protocol VAT enforcement from `82%` to `97%`, directly anchoring Simulation 3's fiscal base.
- **[Step 014] Simulation 5 Verified Findings (`simulations/sim05_finance_real_estate`)**:
  - **The Collateral-Transition Bomb (`SIC K, L`)**: Even Simulation 3's fiscally solvent *Three-Layer Hybrid* accidentally triggers UK commercial bank insolvency (`MinCET1 = 6.15%`, `£201B` bailout, `32.6%` negative equity) if a fast 9%-GDP LVT hits £1.75T of UK 2–5 yr fixed mortgages without balance-sheet restructuring.
  - **Managed Balance-Sheet Bridge Solution**: Pairing LVT with **residential equity deferral**, **BoE/FCA dividend-backed mortgage refinancing**, and **CRE-to-housing/compute rezoning** holds UK Banking **CET1 at `13.92%`** with **`£0B` bailout** (beating a `£340B` Sovereign Mortgage Jubilee).
  - **DC Pension Extinction & Insurance Risk Inversion**: Workplace DC payroll inflows drop `-94%` (`£110B/yr → £6.6B/yr`), requiring SWF retirement absorption; insurance inverts from diversified human Motor/Employer lines (`-78%`) to correlated systemic AI/Cyber/Autonomous tail risks (`+260%`).
- **[Step 016] Human-Authenticity & Sovereign Security Layer (`docs/human_authenticity_and_sovereign_security.md`)**:
  - **The Chess Paradox (Origin Utility in `SIC I, P, Q, R, S`)**: Dividend-rich citizens (`RCLS = 125.4`) naturally sustain a **voluntary Human-Authenticity Economy (~8–15% of citizens)** in bedside care, mentoring, live sport/arts, and social hospitality because human origin *is* the product.
  - **Unpaid Household Care Dividend (`SIC T`)**: ONS values UK unpaid domestic work at **£1.5–1.6T (~52% GDP)**; AI automates ~£458B transport/chores while freeing time-abundant families to reclaim childcare (~£300–450B) and eldercare (~£184B+).
  - **Sovereign Impediments (`SIC O / COORD-14`)**: (1) **Flash-War escalation** between rival AI militaries & non-delegable nuclear/lethal command; (2) **Peelian policing by consent**; (3) **Legal liability black hole** (requiring Strict-Liability Capital Bonding + human Fiduciary Stewards); (4) **Inversion of "no taxation without representation"** once AI/SWF replace payroll taxes, requiring inalienable citizen SWF ownership & constitutional objective-function oversight before transition finishes.
- **[Step 017] Simulation 6 Verified Findings (`simulations/sim06_authenticity_legitimacy`)**:
  - **Material Abundance Alone Fails Legitimacy**: Even a fiscally solvent Three-Layer Hybrid (`RCLS = 125.4`) stalls at `68.3/100` Legitimacy (below 2026's `~72`) without Proof-of-Humanity provenance and constitutional civic locks (`Auth = 3.2%`, `DemLev = 55.1`).
  - **Full Equilibrium Winner (`Constitutional Human-Centered AI Republic`)**: Achieves **`91.7/100` Legitimacy**, **`Gini 0.315`**, **`DemLev 90.1`**, **`Unpaid Care Index 158.8`**, and **`18.2%` active human roles** (`3.0%` MRO + `1.5%` sovereign stewards + `13.7%` Voluntary Authenticity).
  - **5× Proof-of-Humanity Multiplier**: Verified human provenance expands the Voluntary Authenticity Economy 5× (`2.6% → 12.9%` of adults at 65% origin preference; up to `17.8%` at 90% preference), while `0%`-human autonomous technocracy faces a **`91.6%`** 15-year Flash-War/Consent/Liability crisis risk.
- **[Step 031] Simulation 7 Verified Findings (`simulations/sim07_ai_accuracy_errors`)**:
  - **The Self-Inflicted MRO Breakage Cliff ("AI Breaking Things")**: Fallible AI does not merely lose efficiency—uncorrected physical errors actively damage equipment and create new `T4` MRO faults. Under Unconstrained Monoculture, even **`99.0%`-accurate AI** generates `41.1%` of all physical faults, overwhelming a 3% human MRO crew (`Yr-10 Net GDP = 28.1%`, `Min CET1 = 4.4%`). Under Scrap-and-Replace, AI breakage triggers an **Error-Scrap Spiral** (`64.2%` CapEx / `33.0%` Net GDP at `99%` acc).
  - **Correlated "AI CrowdStrike" Monoculture Risk**: A single zero-day or faulty weight update craters Unconstrained Monoculture to **`10.8%` Gross** (`Min CET1 1.9%`) and Hardware-Interlocks-Only Monoculture to **`27.7%` Gross** (`38.3%` GDP-yr lost). A **Full Verification Stack** (Hardware Interlocks + 4-Vendor Model Diversity + `1.5%` Human Auditors, `+3%` CapEx) contains the shock to **`71.4%` Gross** (`8.1%` GDP-yr lost, `15.1%` CET1) and enables even `96%`-accurate AI to sustain **`88.6%` Net GDP**.
  - **The Verification Bottleneck**: Optimal human verification & red-team audit crew scales inversely with raw AI accuracy (`0.5%` @ `99.5%`, `1.5%` @ `98.0%`, `2.0%` @ `95.0%`, `3.0%` @ `92.0%`).














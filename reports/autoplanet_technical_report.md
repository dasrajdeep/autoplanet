# The Last 1% and the Fiscal Cliff: Physical, Geopolitical, Financial, and Institutional Impediments to an Autonomous AI-Driven Economy

**AutoPlanet Working Paper No. 01 (Final Edition 3 — Complete 6-Simulation, 20-Industry Synthesis)**  
**Case Study**: Politically Autonomous Advanced Economy (United Kingdom Archetype) in an Open Multi-Region AI-Trading World  
**Date**: December 24, 2026  
**Traceability & Codebase**: Complete synthesis of AutoPlanet Thought Experiment Steps `000–017` ([thought_experiment_log.md](../logs/thought_experiment_log.md)); all 50 tasks, 6 Python simulation suites, datasets, and 18 vector figures fully reproducible from `data/task_index.json` and `simulations/sim01–sim06`.

---

## Abstract

Recent advances in foundation models, autonomous agents, and Vision-Language-Action (VLA) robotics raise a foundational question for economics and engineering: *how close is artificial intelligence to operating a sovereign modern economy without human labor, and what structural barriers impede total autonomy?* Using a politically autonomous United Kingdom archetype operating within a four-region AI-trading world, we develop a 50-task cross-economy AI assignability index across four operational archetypes—Coordination (`COORD`), Steady-State Operations (`OPS`), Physical Build/Care (`BUILD`), and Maintenance, Repair & Overhaul (`MRO`)—and execute **six coupled quantitative simulations** spanning **all 20 UK SIC 2007 industries (`A–T`)**, calibrated to UK ONS (including the £1.5–1.6T Household Satellite Account), HMRC, OBR, Bank of England, FCA, PPF, Ofgem, Ofwat, UK Parliamentary supply-chain inquiries, and industrial reliability benchmarks.

Our simulations establish eight core findings. **First (The MRO Wall & Last 1% Cliff)**, while AI and existing machinery automate 81–98% of `COORD` and `OPS`, un-automated physical `MRO` acts as an absorbing fault ratchet: at 0% human labor, GDP collapses below 50% by **Day 58** (Legacy SOTA), **Day 287** (Modular Redesign), and **Day 982** (Frontier VLA), whereas a **targeted 1–3% human crew** preserves **78.6%–94.9%** of output. **Second (The Greenfield Scrap-and-Replace Bypass)**, automated full-asset modular turnover achieves a flat 10-year zero-human steady state (`89.2%` Gross GDP) *without* VLA breakthroughs—but **only** under clean-slate robot-native civil standardization (`greenfield_robot_native`), as retrofitted legacy cities suffer urban corridor saturation by Year 10 (`55.3%` Gross / `24.9%` Net GDP). **Third (The Economic Parity Wall)**, at empirical ~4× replace-vs-repair cost ratios, 0%-human Greenfield Scrap-and-Replace burns **44.2% CapEx/GDP (`60.4%` Net GDP)**—strictly inferior to **Modular Redesign + 3% Targeted Human Crew (`89.3%` Net GDP, `18.4%` CapEx)**. **Fourth (The Double Fiscal Squeeze & Capital Flight)**, displacing 97% of jobs erodes 56.4%–75.7% of UK HMRC payroll/consumption revenues; Laissez-Faire (`97% RCLS = 26.8`, Debt/GDP `207.7%`) and Naive 60% AI Profit Taxes (`Capital Index = 32.1%`, Debt/GDP `616.5%`) trigger sovereign gilt crises, while Immobile Taxes alone plateau at `60.0` living standard. Only a **Three-Layer Hybrid**—immobile domestic taxes (LVT, energy/port tolls, Destination Protocol VAT), a flight-proof diversified global Citizen Sovereign Wealth Fund (SWF), and municipal housing/utility commons—achieves solvency (`Debt/GDP = 92.0%`), strong growth (`Yr-15 GDP = 149.7`), and higher living standards (`125.4`, +25.4% above 2026 workers). **Fifth (The Transition Timing Trap)**, delaying non-debt SWF seeding by 3–6 years permanently cuts Year-15 citizen living standards from `125.4` to `71.1–88.6`. **Sixth (Zero-Substitutability Chokepoints & Scrap-and-Replace Geopolitical Fragility)**, disaggregating `SIC C` exposes acute vulnerability to leading-edge chips (`-37.2 pp`), APIs (`-29.7 pp`), rare-earth magnets (`-20.8 pp`), and GOES transformer steel (`-17.2 pp`); because 0%-human Greenfield burns `2.35×` more hardware/yr, it collapses to **`17.8%` GDP in 10 months** under a chip embargo and **`4.5%` GDP** under a dual-region flashpoint. **Friendshoring + Circular Urban Recycling** (`86.5%` peace Net, `84.4%` Gross / `81.2%` Net trough) dominates both stockpiling and 4–7 yr autarky reshoring, while a **Multilateral Energy/Compute Clearinghouse (ATP)** lifts crisis trough by `+7.7 pp` over Fiat/FX and secures `97%` Destination VAT capture. **Seventh (The Hidden Financial Collateral Bomb in `SIC K, L`)**, even Simulation 3's solvent Three-Layer Hybrid triggers UK commercial bank insolvency (`MinCET1 = 6.15%`, `£201B` bailout, `32.6%` negative equity) if a fast 3-year 9%-GDP LVT hits £1.75T of UK 2–5 yr fixed mortgages without balance-sheet bridging. Pairing LVT with **residential equity deferral**, **BoE/FCA dividend-backed mortgage refinancing**, and **CRE rezoning** holds UK Banking **CET1 at `13.92%` (`£0B` bailout)**—while workplace DC payroll inflows drop `-94%` (`£110B/yr → £6.6B/yr`) and insurance inverts from diversified human liability (`-78%`) to correlated AI/cyber systemic tail risk (`+260%`). **Eighth (Human-Authenticity Preference & Sovereign Legitimacy Equilibrium in `SIC I, O, P, Q, R, S, T`)**, material abundance alone fails democratic legitimacy (`68.3/100` for passive consumption), Paternalistic State Welfare erodes democratic bargaining power (`31.6/100`), and `0%`-human Autonomous Technocracy incurs a `91.6%` 15-year Flash-War/Consent/Liability crisis risk. Only a **Constitutional Human-Centered AI Republic**—combining `3.0%` essential technical MRO crew, `1.5%` sovereign/judicial/fiduciary stewards, **Proof-of-Humanity provenance** (expanding the Voluntary Human-Authenticity Economy `5×` to **`13.7%` of adults**), **inalienable citizen SWF equity**, and **binding citizen-assembly objective control**—achieves **`91.7/100` Sovereign Legitimacy**, lower inequality than 2026 (`Gini = 0.315` vs `0.35`), **`90.1` Democratic Leverage**, and a **`+58.8%` unpaid household care dividend (`SIC T`)**.

---

## 1. Introduction & Research Framing

### 1.1 Motivation: Separating AI Capability From Systemic Economic Closure
Contemporary discourse around artificial intelligence frequently extrapolates benchmark performance on digital cognitive tasks directly into macroeconomic forecasts of "full automation." Yet a sovereign economy is a tightly coupled cyber-physical, geopolitical, financial, and constitutional network governed by wear and tear, infrastructure interdependencies, capital-efficiency limits, supply-chain chokepoints, bank collateral rules, revealed human preferences, and sovereign legitimacy.

The **AutoPlanet** research program investigates this gap through structured iterative analysis (Steps `000–017`) and **six coupled quantitative simulations** anchored on a **politically autonomous United Kingdom archetype** operating inside an open four-region AI-trading world.

### 1.2 System Boundary: Political Autonomy in a Multi-Region AI-Trading World
Modeling a politically autonomous UK inside an international system of AI-driven regions avoids unrealistic regional autarky while introducing three structural shifts:
1. **Collapse of Labor-Cost Arbitrage**: Comparative advantage realigns permanently around **immobile geographic endowments**, **installed physical capital stock** (semiconductor fabs, midstream chemical separation, grids, compute clusters), and **protocol trust**.
2. **Protocol, Chokepoint & Physical-Oracle Impediments**: Cross-sovereign settlement requires a post-wage settlement anchor, cryptographic tax enforcement, tamper-evident cargo verification, and resilience against geopolitical cutoffs of zero-substitutability inputs.
3. **Capital-Flight, Collateral & Sovereign-Legitimacy Constraints**: Open capital channels cap mobile taxation, wage-underwritten bank balance sheets face severe collateral shocks, and payroll-tax disappearance inverts the historic democratic link between taxation and representation.

---

## 2. Economic Taxonomy & Task-Level Decomposition

Following **UK SIC 2007 / ONS National Accounts**, a sovereign advanced economy comprises **20 industry sections (`A–T`)** wired through **7 cross-cutting factor markets** (Labor, Capital/Credit, Land/Resources/Spectrum, Energy/Materials/Carbon, Compute/Data/IP, FX/Inter-Regional Trade, Public Finance/Gilts), documented in [uk_economy_taxonomy.md](../docs/uk_economy_taxonomy.md). Empirically, UK Services (`G–U`) generate ~80.0% of GVA (Real Estate ~13.8%, Retail/Wholesale ~9.8%, Prof/Sci/Tech ~8.7%, Health/Care ~8.5%, Finance ~7.9%, Transport ~3.5%), while Manufacturing (~9.0%), Construction (~6.1%), Utilities (~3.1%), Mining (~1.1%), and Agriculture (~0.7%, managing ~69% of UK land) form a non-substitutable ~20% physical backbone—alongside **£1.5–1.6 trillion (~52% GDP)** of unpaid household production (`SIC T`, ONS Household Satellite Account) outside standard GDP.

Reviewing historical automation through Wave 4 AI-Augmented Autonomy ([automation_history_and_ai_augmentation.md](../docs/automation_history_and_ai_augmentation.md)), we decompose every sector into four operational archetypes—`COORD`, `OPS`, `BUILD`, and `MRO`—and compile a machine-readable **50-task AI assignability index** ([data/task_index.json](../data/task_index.json); [docs/task_index.md](../docs/task_index.md)) across tiers **T1** (90–98% SOTA), **T2** (70–88% near-term engineering), **T3** (30–65% human-in-the-loop), and **T4** (10–20% hard impediment).

**Table 1: Distribution of the 50-Task AI Assignability Index Across Operational Archetypes**

| Archetype | Tasks | T1 | T2 | T3 | T4 | Mean Legacy SOTA Coverage | Mean Modular Redesign Ceiling |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`COORD`** (Cognitive, Markets, Trade, Gov) | 14 | 6 | 5 | 2 | 1 | **81.3%** | **90.1%** |
| **`OPS`** (Steady-State Physical Operations) | 14 | 8 | 3 | 3 | 0 | **81.1%** | **94.7%** |
| **`BUILD`** (Construction, Deployment, Care) | 10 | 0 | 3 | 4 | 3 | **45.2%** | **73.6%** |
| **`MRO`** (Maintenance, Repair, Recovery) | 12 | 3 | 2 | 1 | 6 | **47.4%** | **75.5%** |
| **Total Economy Index** | **50** | **17** | **13** | **10** | **10** | **65.9%** | **84.6%** |

Zero `OPS` tasks sit in Tier 4, whereas **6 of 10 Tier 4 hard impediments reside inside `MRO`** (`MRO-07..12`).

---

## 3. Methodology & Coupled Simulation Architecture

### 3.1 Empirical Calibration Benchmarks
Parameters across Simulations 1–6 are anchored to official UK and industrial datasets:
1. **ONS National Accounts & Household Satellite Account**: Sector GVA/workforce weights; GFCF = **17.5% GDP** (baseline Net Disposable GDP = `82.5%` Gross); Labor Share = **54%**; Household Consumption = **62%**; Core Government = **21%**; Disposable-Income **Gini = `0.35`**; Unpaid Household Work (`SIC T`) = **£1.5–1.6T (~52% GDP)** (~£458B transport/domestic logistics, ~£300–450B childcare, ~£184B+ adult care).
2. **Ofgem / Ofwat / Industrial MRO**: ~35–40 CIs/100 customers/yr + **Storm Arwen (2021)** windstorms (>1M outages, 13-day restoration); ~350k–425k km water mains with **127.0–168.5 bursts/1,000 km/yr**; Siemens/Limble downtime (~800 hrs/yr) and technician wrench time (≤3 hrs/shift, lifted **1.9×** by AI diagnostics); empirical repair-vs-replace ratios (2.8–5.0×).
3. **HMRC / OBR 2025/26 Outturn**: Public receipts **~£1.231T (~40% GDP)**; HMRC cash receipts **~£938B (~36% GDP)**: Income Tax (35.0%), NICs (21.4%), VAT (19.3%), Corp Tax (10.7%), Excise (6.6%). Starting Debt/GDP = 100%; baseline gilt yield = 4.2%.
4. **UK Parliamentary Supply-Chain Inquiries**: ~0% UK leading-edge chip foundry (78% East Asia; $15–25B+ and 3–5 yr fab build; EUV scanners $150–400M each); 100% UK import dependence for finished $\text{NdFeB}$ rare-earth magnets (84% Eurasia midstream monopoly; 7–15 yr mine-to-magnet build); limited GOES transformer steel; heavy China/India API concentration.
5. **Bank of England / FCA / PPF Balance Sheets**: Residential mortgages = **£1,750B** (~91% household debt; 2–5 yr fixed resets) on **£8,500B** housing stock (avg £273k); CRE loans = £250B; Corporate/SME = £450B; Bank gilts = £350B; UK Bank CET1 = **£470B** on **£3,120B** RWAs (**15.1% CET1**; BoE buffer `10.5%`, insolvency `7.0%`); UK Pensions = ~£3.2T (~£1.4T private DB w/ LDI; ~£700B private DC w/ £110B/yr payroll inflows).

### 3.2 Coupled Model Mechanics (Simulations 1–6)
- **Simulation 1 (`sim01_mro_bottleneck`)**: 8 coupled UK sectors ($N_s = 1{,}000$ units each) over 5 years daily (12 Monte Carlo seeds) under `legacy_sota`, `modular_redesign`, and `frontier_vla`, with stress-elevated wear (+45%) and seasonal storms skewed toward `T4` MRO:
  $$Y_s(t) = U_s(t) \cdot \min\bigl(1,\; a_{s,\text{OPS}} + 1.4 h_{s,\text{OPS}}\bigr) \cdot \min\bigl(1,\; a_{s,\text{COORD}} + 1.4 h_{s,\text{OPS}}\bigr) \cdot D_s(t)$$
- **Simulation 2 (`sim02_scrap_and_replace`)**: 10-year daily full-asset modular turnover under strict slot conservation, finite parallel Bypass Corridors, and `greenfield_robot_native`, evaluating normalized Net Disposable GDP:
  $$\text{Net GDP}^* = \frac{\text{Gross GDP} - \bigl(\text{Baseline GFCF} + \text{Scrap CapEx} + \text{Standby Cost}\bigr)}{82.5}$$
- **Simulation 3 (`sim03_macro_transition`)**: 15-year quarterly stock-flow transition (97% displacement) integrating mobile capital flight, OECD/BEPS profit-shifting Laffer curve, 3% crew brain drain, gilt vigilante repricing, and Two-Basket CPI (62% AI deflationary vs 38% fixed-supply Baumol scarcity).
- **Simulation 4 (`sim04_trade_chokepoints`)**: 10-year monthly 4-region chokepoint model (`CHIPS`, `RARE_EARTH`, `GOES`, `APIS`) coupling Sim 2's `2.35×` Scrap-and-Replace module burn across four resilience strategies and three post-wage trade protocols.
- **Simulation 5 (`sim05_finance_real_estate`)**: 15-year quarterly principal-conserving UK bank CET1, Basel IRB RWA inflation, LVT house-price capitalization, 2–5 yr mortgage resets, CRE collapse, leveraged DB LDI fire-sales, DC payroll extinction, and insurance risk inversion.
- **Simulation 6 (`sim06_authenticity_legitimacy`)**: 15-year quarterly societal equilibrium integrating Engel's Law discretionary shift, the "Chess Paradox" Proof-of-Humanity authenticity market (`SIC I, P, Q, R, S`), the `SIC T` unpaid household care dividend, Gini inequality, inversion of payroll-tax democratic leverage, and Flash-War/Policing-Consent/Goodhart capture risk (`SIC O / COORD-14`).

---

## 4. Quantitative Results

### 4.1 Simulation 1: The MRO Wall & The "Last 1% Cliff"

**Table 2: Simulation 1 — Year-5 Real GDP (% of Baseline) Under Uniform Withdrawal vs. Targeted Skeleton Crew**

| Remaining Human Workforce | Uniform: Legacy SOTA | Uniform: Modular Redesign | Uniform: Frontier VLA | Targeted Crew: Legacy SOTA | Targeted Crew: Modular Redesign | Targeted Crew: Frontier VLA |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **100% / 50%** | 99.9 / 99.4% | 99.9 / 99.9% | 99.9 / 99.9% | — | — | — |
| **35% / 25%** | **83.8 / 27.6%** | 99.8 / 99.5% | 99.9 / 99.9% | — / 99.5% | — / 99.6% | — / 99.8% |
| **20% / 15%** | 17.5 / 11.0% | **95.1 / 56.9%** | 99.9 / 99.9% | 96.9 / **91.8%** | 99.6 / 99.6% | 99.8 / 99.8% |
| **10% / 5%** | 6.2 / 3.3% | 28.4 / 14.3% | **99.5 / 82.4%** | 86.6 / 76.3% | **99.0** / 92.7% | 99.8 / 99.8% |
| **3% / 2%** | — / 2.0% | — / 8.4% | — / **50.3%** | 66.5 / 59.4% | **90.3** / 87.7% | 97.8 / 96.3% |
| **1%** | — | — | — | **50.1%** | **78.6%** | **94.9%** |
| **0%** | **1.4%** | **5.6%** | **30.4%** | **1.4%** | **5.6%** | **30.4%** |

![Figure 1: Uniform Human Withdrawal Cliff](../simulations/sim01_mro_bottleneck/outputs/chart1_uniform_withdrawal.svg)
![Figure 2: Targeted Human Skeleton Crew](../simulations/sim01_mro_bottleneck/outputs/chart2_targeted_skeleton_crew.svg)
![Figure 3: Zero-Human Collapse Timeline](../simulations/sim01_mro_bottleneck/outputs/chart3_zero_human_decay.svg)

At `0%` humans, any non-zero un-repairable fault rate acts as a one-way absorbing ratchet: collapse (`<50%` GDP) strikes at **Day 58** (Legacy SOTA), **Day 287** (Modular Redesign), and **Day 982 / 2.7 yrs** (Frontier VLA). All top-6 marginal bottlenecks are physical `MRO` tasks: `MRO-12` (+17.91 pp), `MRO-10` (+5.37 pp), `MRO-08` (+2.91 pp), `MRO-11` (+0.74 pp), `MRO-09` (+0.53 pp), and `MRO-07` (+0.44 pp).

---

### 4.2 Simulation 2: Scrap-and-Replace, Corridor Saturation & The Economic Parity Wall

**Table 3: Simulation 2 — 10-Year Zero-Human Survival & Head-to-Head Net Disposable GDP**

| Architecture | Yr-1 Gross | Yr-5 Gross | Yr-10 Gross | CapEx / GDP | Yr-10 Net GDP* | Yr-10 Bypass Sat. (E / W) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **`Legacy SOTA` (0% H + Scrap)** | 46.7% | 2.7% | **0.7%** *(Day 149)* | 218.0% | **0.0%** | 100% / 100% |
| **`Modular Redesign` (0% H + Scrap)** | 82.6% | 78.4% | **55.3%** *(decay)* | 62.9% | **24.9%** | 100% / 100% |
| **`Greenfield Robot-Native` (0% H + Scrap)** | 89.2% | 89.2% | **89.2%** *(flat)* | **43.9%** | **60.6%** | 1.7% / 3.7% |
| **`Greenfield + VLA` (0% H + Scrap)** | 94.1% | 94.1% | **94.1%** *(flat)* | 26.8% | **83.6%** | 0.1% / 0.2% |
| **`Modular + 3% Human Crew` (No Scrap)** | — | — | **90.2%** | **18.4%** | **89.3%** *(winner)* | ~0% / ~0% |

![Figure 4: 10-Year Zero-Human Scrap-and-Replace](../simulations/sim02_scrap_and_replace/outputs/chart1_10y_zero_human_scrap.svg)
![Figure 5: Scrap-Tax Viability Frontier](../simulations/sim02_scrap_and_replace/outputs/chart2_scrap_tax_frontier.svg)
![Figure 6: Aggregate Trade Embargo Stress Test](../simulations/sim02_scrap_and_replace/outputs/chart3_embargo_shock.svg)

Clean-slate standardization (`greenfield_robot_native`) reaches a flat 10-year zero-human steady state (`89.2%` Gross) without VLA breakthroughs, whereas legacy retrofits (`modular_redesign`) fail slowly via urban corridor saturation (`55.3%` Gross / `24.9%` Net). Yet at empirical ~4× replace-vs-repair ratios, 0%-human Greenfield burns `43.9%` CapEx/GDP (`60.4%` Net GDP), losing decisively to **`Modular + 3% Human Crew` (`89.3%` Net GDP, `18.4%` CapEx)**.

---

### 4.3 Simulation 3: Post-Labor Macro Transition, Capital Flight & Sovereign Solvency

**Table 4: Simulation 3A — Year-15 Macroeconomic & Citizen Welfare Outturn (`2026 Baseline = 100`)**

| Policy Regime | Yr-15 GDP | 97% RCLS | Debt / GDP | Max Gilt | CapIdx | 3% Keep | P_Scarc | Crisis? |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **1. Laissez-Faire** *(legacy UK tax)* | `107.7` | **`26.8`** | **`207.7%`** | `9.37%` | `136.0%` | `79.8%` | `147.1%` | **Yes** |
| **2. Naive 60% AI/Corp Tax → UBI** | **`58.8`** | `80.2`* | **`616.5%`** | **`16.81%`** | **`32.1%`** | `63.3%` | `148.1%` | **Yes** |
| **3. Immobile Taxes Only** *(LVT+VAT)* | `123.9` | **`60.0`** | `109.2%` | `4.15%` | `153.0%` | `100.0%` | `128.4%` | No |
| **4. Three-Layer Hybrid** *(SWF+LVT)* | **`149.7`** | **`125.4`** | **`92.0%`** | `4.15%` | `153.0%` | `100.0%` | **`119.8%`** | **No** |
| **5. State-Owned Command AI** | **`79.6`** | `93.4` | `158.8%` | `5.02%` | `107.9%` | `92.4%` | `119.7%` | No |

![Figure 7: Real Citizen Living Standard](../simulations/sim03_macro_transition/outputs/chart1_citizen_living_standard.svg)
![Figure 8: Sovereign Debt-to-GDP Solvency](../simulations/sim03_macro_transition/outputs/chart2_sovereign_debt_solvency.svg)

**Table 5: Simulation 3B — The Transition Timing Trap (Delaying SWF Seeding Under Three-Layer Hybrid)**

| SWF Seed Start Year | Yr-15 Global SWF Equity | Yr-15 Real GDP | 97% Real Living Standard | Yr-15 Debt / GDP |
| :---: | :---: | :---: | :---: | :---: |
| **Year 0 (Today)** | `40.0%` | `149.7` | **`125.4`** | `92.0%` |
| **Year 3** | `22.4%` | `136.4` | **`88.6`** | `100.0%` |
| **Year 6** | `14.4%` | `130.7` | **`71.1`** | `103.9%` |
| **Year 9** | `8.8%` | `126.8` | **`59.0`** | `106.8%` |
| **Year 12** | `5.2%` | `124.4` | **`51.3`** | `108.7%` |

![Figure 9: 3% Elite Crew Brain-Drain Cliff](../simulations/sim03_macro_transition/outputs/chart3_brain_drain_cliff.svg)

---

### 4.4 Simulation 4: Disaggregated Manufacturing Chokepoints & AI Trade Protocols

**Table 6: Simulation 4A — Single-Chokepoint 2-Year 95% Import Cutoff (JIT Status Quo)**

| Chokepoint | `Modular + 3% Crew` Trough (Drop) | `Greenfield 0% Scrap` Trough (Drop) | `Greenfield 0%` Mo to `<50%` | Lost GDP-Yrs (`Mod+3%` / `Grn 0%`) |
| :--- | :---: | :---: | :---: | :---: |
| **`CHIPS`** (AI GPUs / Foundry) | **52.7%** `(-37.2 pp)` | **17.8%** `(-71.1 pp)` | **10 mo** | `88.8%` / `155.9%` |
| **`RARE_EARTH`** (NdFeB Magnets) | **69.1%** `(-20.8 pp)` | **44.0%** `(-44.9 pp)` | **20 mo** | `53.1%` / `104.6%` |
| **`GOES`** (Transformer Steel) | **72.8%** `(-17.2 pp)` | **48.8%** `(-40.1 pp)` | **23 mo** | `44.3%` / `97.7%` |
| **`APIS`** (Pharma & Water Chem) | **60.2%** `(-29.7 pp)` | **59.6%** `(-29.4 pp)` | None | `55.3%` / `54.7%` |

![Figure 10: Single-Chokepoint Embargo](../simulations/sim04_trade_chokepoints/outputs/chart1_single_chokepoint_embargo.svg)

**Table 7: Simulation 4B — Dual-Chokepoint Flashpoint (East Asia 90% + Eurasia 85% + Allied 20% Rationing, 24 Mo)**

| UK Resilience Strategy | Arch | Peace Net* | Trough Gross | Trough Net* | Lost GDP-Yrs |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **1. JIT Status Quo** *(2–3 mo buffer)* | `Mod + 3%` | 89.0% | **29.0%** | **28.7%** | `146.1%` |
| **1. JIT Status Quo** | `Grn 0%` | 60.5% | **4.5%** | **3.0%** | `218.6%` |
| **2. Strategic 18-Mo Stockpile** | `Mod + 3%` | 87.4% | 78.2% | 76.0% | `14.9%` |
| **2. Strategic 18-Mo Stockpile** | `Grn 0%` | 59.0% | **32.5%** | **21.5%** | `100.3%` |
| **3. Friendshoring + Circular Recycling (12m)** | `Mod + 3%` | **86.5%** | **84.4%** *(winner)* | **81.2%** | **`5.9%`** |
| **3. Friendshoring + Circular Recycling (12m)** | `Grn 0%` | 58.1% | 58.9% | 38.5% | `45.0%` |
| **4. Full Domestic Autarky Reshoring (4–7 yr)** | `Mod + 3%` | **81.5%** | 78.5% | 71.7% | `15.5%` |

![Figure 11: Dual-Chokepoint Flashpoint Resilience](../simulations/sim04_trade_chokepoints/outputs/chart2_dual_flashpoint_resilience.svg)

**Table 8: Simulation 4C — Post-Wage Inter-Regional AI Trade Protocols Under Dual-Chokepoint Flashpoint**

| Trade Settlement Protocol | Peace Net* | Trough Gross | Dest. VAT Captured | Lost GDP-Yrs |
| :--- | :---: | :---: | :---: | :---: |
| **A. Sovereign Fiat + Floating FX** *(Status Quo)* | 86.1% | **76.7%** | **82.0%** | `13.7%` |
| **B. Multilateral Energy/Compute Clearinghouse (ATP)** | **86.5%** | **84.4%** | **97.0%** | **`5.9%`** |
| **C. Fragmented Bilateral Barter / Offtake Swaps** | **83.2%** | 79.3% | 92.0% | `7.5%` |

![Figure 12: Inter-Regional AI Trade Protocol Comparison](../simulations/sim04_trade_chokepoints/outputs/chart3_trade_protocol_comparison.svg)

---

### 4.5 Simulation 5: Financial & Real Estate Balance-Sheet Transition (`SIC K, L`)

**Table 9: Simulation 5A — UK Commercial Banking & Real Estate Balance-Sheet Transition (`2026 → 2041`)**

| Financial Transition Architecture | Min CET1* | Min HPI | Peak Neg. Equity | Cumul. Bank Losses | Peak Bailout | State Interv. (% GDP) | Insolvency? | Yr-15 DB Funding |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **1. Laissez-Faire Unmanaged** | **`-5.44%`** | `44.4` | `67.2%` | `£907B` | **`£862B`** | `31.4%` | **Yes** | `76.9%`* |
| **2. Naive 60% AI Tax** *(16.8% Gilts)* | **`-5.20%`** | `38.1` | `75.0%` | `£951B` | **`£876B`** | `31.8%` | **Yes** | **`41.0%`**\* |
| **3. Hybrid — Fast 3-Yr LVT (No Bridge)** | **`6.15%`** | `68.0` | `32.6%` | `£499B` | **`£201B`** | `7.3%` | **Yes** | `86.1%` |
| **4. Hybrid — Managed Bridge** | **`13.92%`** | **`87.8`** | **`10.0%`** | **`£167B`** | **`£0B`** | **`0.0%`** | **No (Winner)** | **`95.8%`** |
| **5. Sovereign Mortgage Jubilee** | `13.72%` | `82.6` | `9.7%` | `£186B` | `£0B` | `12.4%` | No | `97.2%` |

![Figure 13: UK Commercial Bank CET1 Solvency](../simulations/sim05_finance_real_estate/outputs/chart1_bank_cet1_solvency.svg)
![Figure 14: UK Mortgaged Households in Negative Equity](../simulations/sim05_finance_real_estate/outputs/chart2_housing_and_negative_equity.svg)
![Figure 15: LVT Phase-In Speed vs Bank CET1 Frontier](../simulations/sim05_finance_real_estate/outputs/chart3_lvt_phasein_bank_frontier.svg)

---

### 4.6 Simulation 6: Human-Authenticity Economy & Sovereign Democratic Legitimacy (`SIC I, O, P, Q, R, S, T`)

Simulation 6 reveals that **material abundance alone does not produce a legitimate post-labor society** (Table 10, Figure 16). Even Simulation 3 & 5's fiscally solvent, bank-safe Three-Layer Hybrid (`RCLS = 125.4`) falls *below* 2026's democratic baseline (`68.3` vs `~72`) if unlabeled AI slop crowds out human creators (`Voluntary Authenticity = 3.2%`) and weak constitutional locks erode citizen bargaining power (`55.1`). Paternalistic State Welfare compresses income Gini (`0.386`), yet revocable stipends reduce democratic leverage to `31.6` (`70.5%` capture risk), while `0%`-human Autonomous Technocracy faces a `91.6%` 15-year Flash-War/Consent/Liability crisis probability.

**Table 10: Simulation 6A — Year-15 Societal Equilibrium & Sovereign Legitimacy (`2026 Baseline: Gini = 0.35, DemLev = 72, Legit ~72`)**

| Society Architecture | Voluntary Auth. Pop | Total Active Humans | Unpaid Care Idx (`SIC T`) | Gini | Democratic Leverage | 15-Yr Crisis Risk | Sovereign Legitimacy |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **1. Laissez-Faire Techno-Oligarchy** | `0.0%` | `2.9%` | `118.0` | **`0.800`** | **`17.6`** | **`94.7%`** | **`13.2`** |
| **2. Paternalistic State AI Welfare** | `2.7%` | `6.5%` | `138.6` | `0.386` | **`31.6`** | `70.5%` | **`56.2`** |
| **3. 0%-Human Autonomous Technocracy** | `2.0%` | `2.0%` | `136.5` | `0.451` | **`17.6`** | **`91.6%`** | **`43.7`** |
| **4. Three-Layer Hybrid — Passive Consumer** | `3.2%` | `7.2%` | `146.6` | `0.511` | `55.1` | `51.5%` | **`68.3`** |
| **5. Constitutional Human-Centered AI Republic** | **`13.7%`** | **`18.2%`** | **`158.8`** | **`0.315`** | **`90.1`** | **`16.8%`** | **`91.7`** *(winner)* |

![Figure 16: Sovereign Legitimacy & Societal Stability](../simulations/sim06_authenticity_legitimacy/outputs/chart1_sovereign_legitimacy.svg)
![Figure 17: The Chess Paradox — Proof-of-Humanity Multiplier](../simulations/sim06_authenticity_legitimacy/outputs/chart2_chess_paradox_authenticity.svg)
![Figure 18: Solving the No Taxation Without Representation Inversion](../simulations/sim06_authenticity_legitimacy/outputs/chart3_democratic_leverage_inversion.svg)

Experiment 6B (Figure 17) demonstrates the **5× Proof-of-Humanity Multiplier**: raising verified provenance and live-venue trust from `0% → 100%` (at 65% human-origin preference) expands the Voluntary Human-Authenticity Economy from **`2.6% → 12.9%` of adults** (up to `17.8%` at 90% preference). Experiment 6C (Figure 18) proves that solving the inversion of *"No Taxation Without Representation"* requires **both** Inalienable Citizen SWF Ownership (`60–100%`) **and** Binding Constitutional Citizen Assemblies (`90%`), lifting Democratic Leverage to **`87.5–91.9`** while cutting 15-year crisis probability from `48.0% → 16.6%`.

---

### 4.7 Simulation 7: AI Operational Accuracy, Physical Breakage ("AI Breaking Things") & Correlated Cyber/Model Outages

Simulations 1–6 modeled incomplete AI task coverage (`<100%`) and storm degradation, but assumed that once AI handles an in-scope task it executes reliably. Simulation 7 removes that idealization by coupling **raw AI operational accuracy (`90.0% → 99.9%`)** directly to **AI-induced physical breakage** (overloaded transformers, robotic collisions, mismanufactured assemblies adding new faults to the physical MRO backlog), **automated financial execution losses** (calibrated to 2012 Knight Capital / correlated credit mispricing), and **correlated monoculture zero-day outages** (calibrated to the 2024 CrowdStrike global outage).

**Table 11: Simulation 7A & 7B — AI Breakage Cliff (Year-10 Net GDP across Raw Accuracy) & Month-36 "AI CrowdStrike" Shock (`99.0%` Acc)**

| Verification & Safety Stack | Net GDP @ `92%` Acc | Net GDP @ `96%` Acc | Net GDP @ `99%` Acc *(AI-Broken Faults)* | Net GDP @ `99.9%` Acc | Zero-Day Trough *(Lost % GDP-Yr)* | Zero-Day Min CET1 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **1. Unconstrained Monoculture (3% MRO)** | `1.8%` | `4.3%` | **`28.1%`** *(`41.1%`)* | `97.1%` | **`10.8%`** *(`32.5%`)* | **`1.9%`** *(insolvent)* |
| **2. Scrap-and-Replace Monoculture (0% H)** | `10.7%` | `18.7%` | **`33.0%`** *(`64.2%` CapEx!)* | `59.2%` | **`19.5%`** *(`88.1%`)* | **`3.8%`** *(insolvent)* |
| **3. Hardware Interlocks + 3% MRO** | `9.8%` | `28.7%` | `88.5%` *(`9.8%`)* | `97.1%` | **`27.7%`** *(`38.3%`)* | `13.3%` |
| **4. Full Verification Stack** *(Interlocks + 4-Model Diversity + 1.5% Auditors, `+3%` CapEx)* | **`81.6%`** | **`88.6%`** | **`94.3%`** *(`1.6%`)* | `96.1%` | **`71.4%`** *(`8.1%`)* | **`15.1%`** *(winner)* |

![Figure 19: The AI Breakage Cliff — Net GDP vs AI Operational Accuracy](../simulations/sim07_ai_accuracy_errors/outputs/chart1_accuracy_breakage_cliff.svg)
![Figure 20: Correlated AI CrowdStrike Zero-Day Outage](../simulations/sim07_ai_accuracy_errors/outputs/chart2_monoculture_cyber_shock.svg)
![Figure 21: The Verification Bottleneck — Human Auditors vs Net GDP](../simulations/sim07_ai_accuracy_errors/outputs/chart3_verification_frontier.svg)

Three new hard impediments emerge:
1. **The Self-Inflicted MRO Breakage Cliff**: Without deterministic hardware interlocks (DO-178C / SCADA safety relays), even a **`99.0%`-accurate AI** generates **`41.1%` of all physical faults**, overwhelming a 3% human MRO crew (`Net GDP = 28.1%`, `Min CET1 = 4.4%`). Under Scrap-and-Replace, AI errors trigger an **Error-Scrap Spiral**, exploding CapEx to `64.2%` at `99%` accuracy.
2. **Correlated Monoculture Fragility ("AI CrowdStrike")**: Even with hardware interlocks protecting physical equipment (`Min CET1 = 13.3%`), running 80–85% of the economy on one model vendor causes a single zero-day or faulty weight update to crater output to **`27.7%`** (`38.3%` GDP-yr lost). **4-Vendor Multi-Model Diversity + Interlocks** cuts shock damage by **79–91%** (`71.4%` trough, `8.1%` GDP-yr lost, `15.1%` CET1).
3. **The Verification Bottleneck (Experiment 7C)**: Optimal human verification & red-team audit staffing scales inversely with raw AI reliability—**`0.5%`** at `99.5%` accuracy, **`1.5%`** at `98.0%`, **`2.0%`** at `95.0%` (`+17.2 pp` Net GDP vs `0%` audit), and **`3.0%`** at `92.0%` (`+34.5 pp` Net GDP).

---

## 5. Complete Synthesis: Six Layers of Impediments & The Post-Labor Human Equilibrium

Total (`100%`) economic autonomy is impeded across **six interacting layers**:
1. **Physical & Thermodynamic (`Sim 1–2`)**: Unstructured field `MRO` (`MRO-07..12`), storm/black-swan recovery, and legacy urban corridor saturation—overcome without VLA breakthroughs only by clean-slate `greenfield_robot_native` civil rebuilds.
2. **AI Reliability, Breakage & Verification (`Sim 7`)**: Fallible AI actively breaks physical infrastructure, amplifies Scrap-Tax CapEx, causes correlated financial losses, and suffers monoculture zero-day blackouts—solved only by **Deterministic Hardware Interlocks + Multi-Vendor Model Diversity + 1.0–1.5% Human Verification Stewards** (`~3%` CapEx overhead).
3. **Capital-Efficiency (`Sim 2`)**: The **Economic Parity Wall** (`43.9%` CapEx / `60.4%` Net GDP at 0% humans vs `18.4%` CapEx / `89.3%` Net GDP with a 3% human crew).
4. **Geopolitical Supply-Chain & Protocol (`Sim 4`)**: Zero-substitutability `CHIPS`/`RARE_EARTH`/`GOES`/`APIS`, the **`2.35×` Scrap-and-Replace blockade trap**, 4.5–7 yr reshoring lags, and Fiat/FX VAT leakage—solved by **Friendshoring + Circular Recycling + Multilateral Energy/Compute Clearinghouse (ATP)**.
5. **Macro-Fiscal & Financial Balance Sheet (`Sim 3, 5`)**: 56–76% HMRC base erosion, Capital Flight, **3-Year SWF Timing Trap**, 3% Crew Brain Drain (`30–35%` Laffer peak), **Fast-LVT Bank Insolvency Bomb (`6.15%` CET1)**, DC pension extinction (`-94%`), and correlated AI insurance inversion (`+260%`)—solved by **Three-Layer Hybrid + Managed Balance-Sheet Bridge**.
6. **Epistemic, Preference & Sovereign Legitimacy (`Sim 6`)**: Hayekian preference blindness, the Chess Paradox (unlabeled AI slop destroying authenticity markets), Legal Liability Black Hole, Flash-War escalation, Peelian policing consent, and the Payroll-Tax Democracy Inversion—solved by **Constitutional Human-Centered AI Republic** institutions (Inalienable Citizen SWF + Binding Citizen Assemblies + Proof-of-Humanity + Strict-Liability Bonding + Human Command Brakes).

**The Full AutoPlanet Post-Labor Equilibrium (100% of UK SIC `A–T` Covered)**: Rather than `0%` human activity, a prosperous, resilient, democratic AI-driven sovereign settles at **`~19–20%` active human roles** (`3.0%` essential technical MRO/blockade shield + `1.0–1.5%` AI verification & red-team auditors + `1.5%` sovereign/judicial/fiduciary stewards + `13.7%` voluntary human-authenticity creators/carers) plus **`~80%` time-abundant household/civic/leisure participation** (`+58.8%` unpaid family care welfare).

---

## 6. Transition to Interactive Visualization (`AutoPlanet Sim`)

All **20 UK SIC 2007 industries** and all **6 verified simulation engines** now form a closed, quantitatively grounded specification for **`AutoPlanet Sim`**—an interactive, Civilization-style hex-grid sovereign economy simulator where players progressively replace human roles with AI alternatives across Energy, Water, Ports, Fabs, Farms, Data Centers, Banking/Housing, Authenticity/Culture, and Sovereign Governance tiles, managing real-time MRO queues, Scrap-and-Replace CapEx, LVT/SWF/Bank Bridge policies, chokepoint embargoes, winter storms, and democratic legitimacy live.

---

## 7. References & Reproducibility Appendix

- **ONS / HMRC / OBR**: UK National Accounts (SIC 2007 GVA, GFCF 17.5%, Labor Share 54%, Consumption 62%, Gini 0.35, House Price Index £273k); *Household Satellite Account* (£1.5–1.6T unpaid work / ~52% GDP); *UK Tax Receipts 2025/26 Outturn* (£938B HMRC / £1.231T public receipts).
- **Bank of England / FCA / PPF**: MLAR (£1.73–1.77T residential mortgages); UK Banking Regulatory Capital (£470B CET1 / £3.12T RWAs = 15.1%); *Purple Book* & ONS pension surveys (~£3.2T assets).
- **UK Parliament / Critical Imports Strategy**: Supply-chain inquiries (~0% leading-edge UK foundry, 100% $\text{NdFeB}$ magnet import dependence, GOES steel, Asian API concentration) and empirical fab ($15–25B+, 3–5 yr) & rare-earth mine-to-magnet (7–15 yr) build times.
- **Ofgem / Ofwat / Industrial Reliability**: IIS baselines & *Storm Arwen (2021) Review*; Discover Water mains bursts (127–168.5/1,000 km/yr); Siemens/Limble downtime & wrench-time surveys; industrial repair-vs-replace ratios.
- **Reproducible Workspace**: [logs/thought_experiment_log.md](../logs/thought_experiment_log.md), [data/task_index.json](../data/task_index.json), Python 3.11 suites [sim01](../simulations/sim01_mro_bottleneck/sim_mro_economy.py)–[sim07](../simulations/sim07_ai_accuracy_errors/sim_ai_accuracy_errors.py), and playable 10-nation hex simulator [app/autoplanet_sim/index.html](../app/autoplanet_sim/index.html).

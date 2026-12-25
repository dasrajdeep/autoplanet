# Simulation 4: Disaggregated Manufacturing Chokepoints & Inter-Regional AI Trade Protocol

## Objective
Resolve the aggregate-import blind spot identified in Simulation 2C and Step 010 by disaggregating **four empirically grounded, zero-substitutability UK physical chokepoints (`SIC C + EXT`)** across a **4-region AI-trading world**, testing:
1. Single-chokepoint 2-year embargoes (`CHIPS`, `RARE_EARTH`, `GOES`, `APIS`) comparing **`Modular + 3% Human Crew`** vs. **`Greenfield 0%-Human Scrap-and-Replace`** (which burns 2.35× more physical modules/yr).
2. Dual-chokepoint geopolitical flashpoint (simultaneous East Asia + Eurasia cutoff) across 4 sovereign resilience strategies (JIT Status Quo, 18-Month Stockpile, Friendshoring + Circular Urban Recycling, and Full Domestic Autarky Reshoring).
3. Three post-wage Inter-Regional AI Trade Protocols (Sovereign Fiat/FX, Multilateral Energy/Compute Clearinghouse with cryptographic Destination VAT & IoT Oracles, and Bilateral Barter Swaps).

## Empirical Calibration Sources
- **UK Parliamentary Inquiries & Critical Imports Strategy**: ~0% domestic leading-edge chip fabrication; 100% import dependence for finished rare-earth ($\text{NdFeB}$) permanent magnets; limited GOES transformer steel; overwhelming Asia (China/India) concentration for Active Pharmaceutical Ingredients (APIs).
- **Industrial Reshoring Lead Times & Costs**: Leading-edge semiconductor fab = $15–25B+, 3–5 years (60–70% WFE, ASML EUV scanners $150–400M each, 18–24 mo tool lead time); rare-earth mine-to-magnet = 7–15 years.

## Running
```bash
python simulations/sim04_trade_chokepoints/sim_trade_chokepoints.py
```

## Summary of Verified Results (Step 013)
- **Single-Chokepoint 2-Year 95% Cutoff (JIT Status Quo)**:
  - `CHIPS`: `Mod+3% Crew` drops to `52.7%` (-37.2 pp); **`Greenfield 0% Scrap` collapses to `17.8%` (-71.1 pp, <50% in 10 months!)**.
  - `RARE_EARTH`: `Mod+3% Crew` drops to `69.1%`; **`Greenfield 0% Scrap` collapses to `44.0%` (<50% in 20 months)**.
  - `GOES`: `Mod+3% Crew` drops to `72.8%`; **`Greenfield 0% Scrap` collapses to `48.8%` (<50% in 23 months)**.
  - `APIS`: Both drop to `~60%` (-29.5 pp, NHS/Water shock in 12 months).
- **Dual-Chokepoint Flashpoint (East Asia 90% + Eurasia 85% + Allied 20% Rationing, 24 Mo)**:
  - `1. JIT Status Quo`: `Mod+3%` troughs at `29.0%` Gross (`28.7%` Net); `Greenfield 0%` annihilated to `4.5%` Gross (`3.0%` Net).
  - `2. Strategic 18-Mo Stockpile`: `Mod+3%` troughs at `78.2%` Gross (`76.0%` Net); `Greenfield 0%` still collapses to `32.5%` Gross (`21.5%` Net).
  - `3. Friendshoring + Circular Urban Recycling (12m Buf)`: **Pareto Winner** — `86.5%` Peace Net (-2.5 pp insurance cost), **`84.4%` Gross / `81.2%` Net trough** (`5.9%` lost GDP-yr, cutting damage by 96% vs JIT!).
  - `4. Full Domestic Autarky Reshoring (4-7 yr build)`: Worse in *both* peace (`81.5%` Net) and Year-2 crisis (`78.5%` Gross / `71.7%` Net) due to the empirical 4–7 yr fab/refinery build lag!
- **Trade Protocol Comparison**: Multilateral Energy/Compute Clearinghouse (`84.4%` trough, `97%` Destination VAT capture) outperforms Sovereign Fiat/FX (`76.7%` trough, `82%` VAT capture) and Bilateral Barter (`83.2%` peacetime Net due to matching friction).
- **Visualizations**:
  - [chart1_single_chokepoint_embargo.svg](outputs/chart1_single_chokepoint_embargo.svg)
  - [chart2_dual_flashpoint_resilience.svg](outputs/chart2_dual_flashpoint_resilience.svg)
  - [chart3_trade_protocol_comparison.svg](outputs/chart3_trade_protocol_comparison.svg)

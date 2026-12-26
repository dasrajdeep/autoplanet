# AutoPlanet Sim — Interactive Sovereign AI Economy Simulator

A zero-dependency, browser-based grand-strategy hex-grid simulator modeling an AI-driven sovereign economic transition across **18 disaggregated economic districts** and **3 external AI-trading world regions** (`East Asia Fab Hub`, `Eurasia Midstream`, `Allied Bloc`).

## Quick Start

`AutoPlanet Sim` uses pure HTML5, CSS3, SVG, Canvas, and vanilla JavaScript — **no build step, no package install, and no backend server required**.

- **Option A (Direct Open)**: Open `app/autoplanet_sim/index.html` directly in Chrome, Edge, Firefox, or Safari.
- **Option B (Local HTTP Server)**:
  ```bash
  cd app/autoplanet_sim
  python -m http.server 8080
  ```
  Then open `http://localhost:8080`.

### Shareable Deep-Link Parameters
You can jump directly to any sovereign nation, preset, turn count, or mid-game shock using URL query strings:
- `index.html?nation=uk&preset=optimum&turns=60` — Year-15 UK Constitutional AI Republic Scorecard
- `index.html?nation=tw&preset=greenfield_scrap&turns=22&shock=chips` — Taiwan (`88%` domestic CHIPS) weathering a Chip Embargo
- `index.html?nation=us&preset=fast_lvt&turns=60` — US 30-year fixed mortgages cushioning a Fast LVT stress test
- `index.html?nation=no&preset=optimum&turns=60` — Norway Day-1 Citizen SWF transition

### Sovereign Nation Selector (10 National-Account Archetypes)
Switch live between **10 sovereign nations** (`nations.js`), each calibrated with explicit **18-district GVA vectors** from official 2024–2025 national accounts (`ONS`, `BEA`, `SSB`, `Cabinet Office ESRI`, `SingStat`, `Destatis`, `DGBAS`, `NBS`, `MoSPI`, `FCSC`), **IMF WEO 2025 gross debt**, **BIS / central-bank CET1 & household debt**, **OECD / World Bank labor share & Gini**, **SWF % GDP**, and domestic chokepoint shares (`CHIPS`, `RARE_EARTH`, `GOES`, `APIS`). See [docs/country_calibrations.md](../../docs/country_calibrations.md) for the complete data tables and calibration scope.
`UK` · `USA` · `Norway` · `Japan` · `Singapore` · `Germany` · `Taiwan` · `China` · `India` · `UAE`.

---

## What You Can Test Live

### 1. Six Scenario Presets
| Preset | Key Dynamics Demonstrated |
| :--- | :--- |
| **Constitutional AI Republic (Optimum)** | Modular Redesign + 3% MRO crew + Three-Layer Fiscal Hybrid + Managed Bank Bridge + Friendshoring/Recycling + ATP + 90% PoH/Citizen Assembly → Year-15 Gross GDP `~151`, Net `~145%`, RCLS `~123`, CET1 `~15%`, Legitimacy `~91`. |
| **Drop-in 0% Humans (MRO Cliff)** | Legacy SOTA at 0% humans collapses via the `T4` physical MRO Wall (`Gross GDP < 5`). |
| **Greenfield 0% Scrap-and-Replace** | Survives peacetime at 0% humans (`Gross ~142`), **but** pays the Scrap Tax (`~50%` CapEx → `~87%` Net GDP) and collapses under a Chip Embargo due to `2.35×` hardware burn. |
| **Naive 60% AI Tax (Bond Crash)** | Capital flight + OECD profit shifting + unfunded real UBI floor triggers sovereign bond crisis (`Debt/GDP > 800%`). |
| **Fast LVT Without Bank Bridge** | Strong macro GDP (`~151`) hides a residential LVT + mortgage refi balance-sheet bomb that breaches Bank `CET1 < 7.0%` insolvency in high-leverage mortgage economies. |
| **Laissez-Faire Techno-Oligarchy** | High Gross GDP (`~141`) paired with extreme inequality (`Gini 0.80`), RCLS collapse (`~39`), banking failure, and democratic legitimacy collapse (`~19`). |

### 2. Interactive Map Lenses & Per-District Human Overrides
- **4 Hex Lenses**: `Uptime & MRO`, `AI Automation %`, `Chokepoint Risk`, and `Corridor Sat.`.
- **Click Any of the 18 Hex Districts** to inspect its exact `OPS / COORD / MRO` AI coverage, GVA share, MRO backlog, corridor saturation, and active human staffing — and toggle **Per-District Human Overrides** (`Follow Global`, `+Keep Humans`, or `Force 0% H`) to test replacing or retaining humans on individual infrastructure tiles (e.g., forcing `0% H` on `HV Grid` or `Water Grid` alone to watch Leontief contagion ripple across the UK).

### 3. Live External Shock Injectors
- **⚡ Localized Physical Shock** (e.g., *Storm Arwen*, *Nankai Seismic Shock*, *Super Typhoon*): Surges overhead grid and water-main `T4` fault rates `5×`.
- **🔥 Chip Embargo (24 Mo)**: Cuts `95%` of leading-edge GPU imports across external trade routes.
- **⚠ Dual Flashpoint (24 Mo)**: Simultaneous East Asia (`90%`) + Eurasia (`85%`) cutoff with `20%` Allied rationing.
- **🐛 AI Bug / Cyberattack (6 Mo)**: Correlated faulty weight update or zero-day exploit striking automated sectors simultaneously—devastating under Single Monoculture (`85%` blast radius), contained under Multi-Model Diversity + Hardware Interlocks (`24%` blast radius).

### 4. 2041 End-of-Transition Scorecard & Endless Mode
- At **Turn 60 (`2041 Q1`)**—or anytime via the **🏆 Grade** button—the simulator opens a 5-pillar Sovereign Transition Scorecard (`S / A / B / C / D / F`) with systemic failure caps (banking insolvency, sovereign bond bankruptcy, legitimacy collapse).
- Click **`∞ Continue Endless Mode (Turn 61+)`** to unlock **Turn 61+** indefinitely and stress-test long-run steady-state compounding or late shocks.

## Architecture
- `index.html` — Responsive 3-column strategic command HUD, How-to-Play Guide, and 2041 Scorecard Modal.
- `styles.css` — Dark-mode telemetry styling, modal layout, and animated SVG trade arcs.
- `nations.js` — 10 empirically calibrated sovereign nation profiles (`uk`, `us`, `no`, `jp`, `sg`, `de`, `tw`, `cn`, `in`, `ae`).
- `engine.js` — Quarterly (`2026 Q1 → 2041 Q1+`) sovereign economy engine & 5-pillar Scorecard grader.
- `ui.js` — Interactive SVG hex renderer, Canvas sparklines, nation/policy controls, and dispatch log.

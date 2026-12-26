# AutoPlanet Sovereign Nation Calibrations (Official National Accounts & Macro-Financial Sources)

All 10 playable sovereign archetypes in [app/autoplanet_sim/nations.js](../app/autoplanet_sim/nations.js) are calibrated from official **2024–2025 national statistical accounts**, **IMF World Economic Outlook (WEO)**, **BIS / central bank financial stability reports**, **OECD / World Bank**, and **USGS / SIA supply-chain data**.

---

## 1. Master Macroeconomic, Fiscal & Banking Calibration Table

| Nation | Primary National Accounts Source | Gross Debt (% GDP, IMF WEO 2025) | 10-Yr Bond Yield (2025) | Bank CET1 % (BIS / CB) | Household Debt (% GDP, BIS/CEIC) | SWF Assets (% GDP) | Labor Share (% GDP) | Gini (Disp.) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **UK (`uk`)** | ONS (`UK SIC 2007`), HMRC, BoE | `100.0%` *(2026 base)* | `4.20%` | `15.1%` | `~64%` *(mortgages £1.75T)* | `~2%` | `54%` | `0.350` |
| **USA (`us`)** | BEA (`NAICS`), Fed, IMF | `125.0%` | `4.18%` | `13.3%` | `68.5%` *(30-yr fixed)* | `~1%` | `57%` | `0.385` |
| **Norway (`no`)** | SSB (`SN2007`), Norges Bank | `40.0%` | `4.09%` | `17.8%` | `87.5%` *(floating/short)* | **`330%`** *(GPFG)* | `51%` | `0.265` |
| **Japan (`jp`)** | Cabinet Office (`ESRI / JSIC`), BoJ | **`230.0%`** | `2.00%` | `12.0%` | `60.5%` | `~4%` *(excl. GPIF)* | `54%` | `0.335` |
| **Singapore (`sg`)** | SingStat (`SSIC`), MAS | `176.0%` *(asset-backed)* | `2.25%` | `14.8%` | `48.0%` *(HDB leasehold)* | **`180%`** *(GIC/Temasek)* | `38%` | `0.375` |
| **Germany (`de`)** | Destatis (`WZ 2008`), ECB/Buba | `64.0%` | `3.25%` | `16.0%` | `49.0%` *(10-yr+ fixed)* | `~2%` | `54%` | `0.300` |
| **Taiwan (`tw`)** | DGBAS, CBC Taiwan | `26.2%` | `1.92%` | `12.0%` | **`94.3%`** | `~5%` | `46%` | `0.338` |
| **China (`cn`)** | NBS, PBoC, IMF | `96.0%` | `1.70%` | `11.0%` | `59.0%` *(+high CRE)* | `20%` *(CIC/SAFE)* | `51%` | `0.375` |
| **India (`in`)** | MoSPI (`NIC 2008`), RBI | `81.0%` | `6.63%` | `15.0%` | `45.0%` | `~1%` | `38%` | `0.340` |
| **UAE (`ae`)** | FCSC, CBUAE | `33.9%` | `4.35%` | `16.8%` | `24.5%` | **`250%`** *(ADIA/Mubadala)* | `37%` | `0.380` |

---

## 2. Official 18-District GVA Sector Allocation (% of GDP, Sum = 100.0%)

Each country's official national-account output shares are mapped onto the 18 districts in `AutoPlanet Sim`:

| Country | Agri (`A`) | Energy/Mining/Util (`B,D,E`) | Mfg (`C`) | Constr (`F`) | Trade/Log/Ports (`G,H`) | ICT/AI (`J`) | Finance (`K`) | Real Estate (`L`) | Prof/R&D (`M,N`) | Health/Edu/Gov/Culture/Civic (`I,O,P,Q,R,S,T`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **UK** *(ONS)* | `0.7%` | `4.2%` | `9.0%` | `6.1%` | `8.5%` | `11.0%` | `11.5%` | `13.8%` | `10.2%` | `25.0%` |
| **USA** *(BEA)* | `1.0%` | `3.8%` | `9.8%` | `4.5%` | `10.2%` | `7.2%` | `8.9%` | `13.6%` | `13.2%` | `27.8%` |
| **Norway** *(SSB)* | `1.8%` | **`25.4%`** | `6.5%` | `5.8%` | `9.5%` | `5.0%` | `5.5%` | `8.5%` | `8.0%` | `24.0%` |
| **Japan** *(ESRI)* | `1.0%` | `3.2%` | **`18.8%`** | `5.8%` | `13.2%` | `6.5%` | `5.2%` | `11.8%` | `9.5%` | `25.0%` |
| **Singapore** *(SingStat)* | `0.1%` | `2.4%` | **`18.5%`** | `4.0%` | **`27.8%`** | `6.3%` | **`14.0%`** | `7.0%` | `8.1%` | `11.8%` |
| **Germany** *(Destatis)* | `0.9%` | `3.4%` | **`19.6%`** | `4.8%` | `11.8%` | `6.2%` | `4.5%` | `10.8%` | `12.0%` | `26.0%` |
| **Taiwan** *(DGBAS)* | `1.5%` | `2.6%` | **`39.5%`** | `2.5%` | `14.8%` | `4.5%` | `6.8%` | `7.8%` | `5.5%` | `14.5%` |
| **China** *(NBS)* | `6.8%` | `5.4%` | **`25.0%`** | `6.7%` | `13.8%` | `5.2%` | `7.8%` | `6.5%` | `6.8%` | `16.0%` |
| **India** *(MoSPI)* | **`17.8%`** | `4.4%` | `15.2%` | `8.8%` | `13.8%` | `5.8%` | `6.8%` | `9.2%` | `6.0%` | `12.2%` |
| **UAE** *(FCSC)* | `0.8%` | **`24.2%`** | `9.8%` | `8.6%` | **`17.4%`** | `4.2%` | `10.1%` | `6.8%` | `5.6%` | `12.5%` |

---

## 3. Structural Mechanics & Remaining Stylized Parameters
- **Normalized Balance-Sheet Scaling**: All 10 economies operate on a `100.0 = 2026 Base GDP` index so results compare cleanly across countries. Bank residential mortgage books (`resMortgageBn`) are scaled directly from each country's BIS household debt-to-GDP ratio relative to the UK's £1,750B benchmark, and `initCet1Bn / initRwaBn` matches each nation's exact BIS/central-bank CET1 ratio.
- **Sovereign Wealth Fund Mapping**: Countries with large pre-existing SWFs (Norway `330%` GDP, UAE `250%` GDP, Singapore `180%` GDP, China `20%` GDP) begin with proportional `initSwfEquity` (`0.38`, `0.34`, `0.28`, `0.10`), capturing their head start on citizen dividend funding.
- **Stylized Structural Multipliers**: Physical infrastructure modernity (`bypassCapMult`), robotics deployment headstart (`sotaBoost`), reserve-currency bond spread cushioning (`bondCushion`), and localized climate/seismic hazard multipliers (`hazardMult`) remain comparative engineering estimates reflecting documented structural differences (e.g., US 30-yr fixed mortgages `refiStressMult = 0.28`, Singapore HDB public leasehold `lvtShockMult = 0.55`, Japan/Taiwan seismic & typhoon exposure `hazardMult = 1.15–1.18`).

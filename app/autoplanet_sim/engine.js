/**
 * AutoPlanet Sim — Sovereign AI Economy Engine
 * ============================================
 * Quarterly (1 Turn = 1 Quarter, 2026 Q1 -> 2041 Q1+) real-time macroeconomic,
 * infrastructure, supply-chain, banking, and governance engine across 18 districts
 * and 3 external AI-trading regional nodes.
 */

window.AutoPlanetEngine = (() => {
  // 18 Disaggregated UK SIC 2007 Hex Districts (Axial coordinates q, r centered on stylized Great Britain)
  const TILE_DEFS = [
    {
      id: "wind_grid", name: "North Sea Wind & HV Grid", short: "HV Grid", sic: "SIC D",
      q: 0, r: -2, icon: "⚡", gva: 1.2, wf: 0.5, mroShare: 0.24, hazard: 0.0023, stormSens: 5.5,
      sota: { ops: 0.97, coord: 0.98, mro: 0.17, swap: 0.22 },
      mod:  { ops: 0.99, coord: 0.99, mro: 0.55, swap: 0.82 },
      chokepoint: "GOES", deps: ["compute_ai"],
      desc: "High-voltage overhead & offshore transmission grid. Vulnerable to extreme-weather T4 faults & GOES transformer bottlenecks."
    },
    {
      id: "baseload", name: "Nuclear & Gas Baseload", short: "Baseload", sic: "SIC D",
      q: -1, r: -2, icon: "☢", gva: 0.8, wf: 0.3, mroShare: 0.22, hazard: 0.0018, stormSens: 2.0,
      sota: { ops: 0.96, coord: 0.98, mro: 0.15, swap: 0.20 },
      mod:  { ops: 0.99, coord: 0.99, mro: 0.52, swap: 0.78 },
      chokepoint: "GOES", deps: ["water_mains"],
      desc: "Firm zero-carbon baseload generation. Ultra-precision MRO-10 turbine/core maintenance resists full automation."
    },
    {
      id: "minerals_rec", name: "North Sea & Urban Recycling", short: "Recycling", sic: "SIC B/E",
      q: 1, r: -2, icon: "♻", gva: 1.1, wf: 0.5, mroShare: 0.16, hazard: 0.0030, stormSens: 2.5,
      sota: { ops: 0.92, coord: 0.96, mro: 0.34, swap: 0.55 },
      mod:  { ops: 0.97, coord: 0.99, mro: 0.70, swap: 0.92 },
      chokepoint: "RARE_EARTH", deps: ["wind_grid"],
      desc: "Resource extraction plus automated robotic disassembly recovering NdFeB rare-earth magnets from retired EVs & turbines."
    },
    {
      id: "arable_ag", name: "East Anglia Arable & Greenhouses", short: "Agri-Food", sic: "SIC A",
      q: 1, r: -1, icon: "🌾", gva: 0.7, wf: 1.0, mroShare: 0.14, hazard: 0.0031, stormSens: 3.0,
      sota: { ops: 0.84, coord: 0.96, mro: 0.35, swap: 0.55 },
      mod:  { ops: 0.94, coord: 0.99, mro: 0.70, swap: 0.92 },
      chokepoint: "RARE_EARTH", deps: ["water_mains", "freight_rail"],
      desc: "GPS-autonomous broad-acre farming & climate greenhouses. Field repairs in mud/weather remain T4 MRO-07."
    },
    {
      id: "robotics_fab", name: "Midlands Modular Robotics Fab", short: "Mfg & Fabs", sic: "SIC C",
      q: -1, r: -1, icon: "🏭", gva: 9.0, wf: 7.4, mroShare: 0.10, hazard: 0.0036, stormSens: 1.4,
      sota: { ops: 0.74, coord: 0.87, mro: 0.41, swap: 0.42 },
      mod:  { ops: 0.92, coord: 0.97, mro: 0.72, swap: 0.88 },
      chokepoint: "RARE_EARTH", deps: ["wind_grid", "freight_rail", "port_trade"],
      desc: "High-volume CNC, workcells, pharma formulation & modular hardware production. Relies on NdFeB magnets & chips."
    },
    {
      id: "prefab_build", name: "Modular Prefab & Civil Yards", short: "Build/Civil", sic: "SIC F",
      q: -2, r: 0, icon: "🏗", gva: 6.1, wf: 6.6, mroShare: 0.12, hazard: 0.0029, stormSens: 2.2,
      sota: { ops: 0.54, coord: 0.87, mro: 0.36, swap: 0.48 },
      mod:  { ops: 0.79, coord: 0.97, mro: 0.70, swap: 0.90 },
      chokepoint: "RARE_EARTH", deps: ["robotics_fab", "freight_rail"],
      desc: "Factory-prefab housing & utility tunnels. Legacy building retrofits remain difficult unstructured field work."
    },
    {
      id: "water_mains", name: "Thames Water & Utility Tunnels", short: "Water Grid", sic: "SIC E",
      q: 0, r: -1, icon: "💧", gva: 1.1, wf: 0.6, mroShare: 0.28, hazard: 0.0028, stormSens: 3.5,
      sota: { ops: 0.96, coord: 0.98, mro: 0.16, swap: 0.18 },
      mod:  { ops: 0.99, coord: 0.99, mro: 0.51, swap: 0.76 },
      chokepoint: "APIS", deps: ["wind_grid"],
      desc: "Municipal water mains & underground utility tunnels. Legacy streets saturate rapidly under 0%-human bypass."
    },
    {
      id: "freight_rail", name: "National Rail & AV Freight", short: "Logistics", sic: "SIC H/G",
      q: -1, r: 0, icon: "🚆", gva: 5.5, wf: 6.0, mroShare: 0.12, hazard: 0.0033, stormSens: 2.6,
      sota: { ops: 0.81, coord: 0.91, mro: 0.46, swap: 0.52 },
      mod:  { ops: 0.95, coord: 0.97, mro: 0.76, swap: 0.90 },
      chokepoint: "RARE_EARTH", deps: ["wind_grid", "compute_ai"],
      desc: "GoA4 driverless rail, AV highway freight & AS/RS warehouses connecting ports, factories, and cities."
    },
    {
      id: "port_trade", name: "Felixstowe Automated Port", short: "Trade Port", sic: "SIC H/EXT",
      q: 2, r: -1, icon: "⚓", gva: 3.0, wf: 2.8, mroShare: 0.14, hazard: 0.0030, stormSens: 3.2,
      sota: { ops: 0.88, coord: 0.94, mro: 0.45, swap: 0.50 },
      mod:  { ops: 0.98, coord: 0.99, mro: 0.76, swap: 0.90 },
      chokepoint: "CHIPS", deps: ["wind_grid", "compute_ai"],
      desc: "Inter-regional AI Trade Protocol gateway with automated STS cranes, IoT physical oracles & Destination VAT border."
    },
    {
      id: "compute_ai", name: "London Compute & AI Cluster", short: "AI Compute", sic: "SIC J",
      q: 0, r: 0, icon: "🖥", gva: 14.5, wf: 8.5, mroShare: 0.06, hazard: 0.0024, stormSens: 1.2,
      sota: { ops: 0.95, coord: 0.94, mro: 0.81, swap: 0.78 },
      mod:  { ops: 0.99, coord: 0.98, mro: 0.92, swap: 0.96 },
      chokepoint: "CHIPS", deps: ["wind_grid", "baseload", "water_mains"],
      desc: "Core AI inference/training & cloud COORD backbone. High modular rack MRO, heavily reliant on leading-edge 2nm silicon."
    },
    {
      id: "city_finance", name: "City of London Clearing & Banks", short: "Finance/CET1", sic: "SIC K",
      q: 1, r: 0, icon: "🏦", gva: 11.5, wf: 8.0, mroShare: 0.05, hazard: 0.0018, stormSens: 1.1,
      sota: { ops: 0.96, coord: 0.96, mro: 0.85, swap: 0.82 },
      mod:  { ops: 0.99, coord: 0.99, mro: 0.94, swap: 0.96 },
      chokepoint: "CHIPS", deps: ["compute_ai", "housing_re"],
      desc: "Commercial banking (CET1 capital), residential mortgages, pensions, Citizen SWF & systemic AI insurance."
    },
    {
      id: "housing_re", name: "Metro Housing & Land Commons", short: "Real Estate", sic: "SIC L",
      q: 0, r: 1, icon: "🏘", gva: 13.8, wf: 4.5, mroShare: 0.08, hazard: 0.0016, stormSens: 1.8,
      sota: { ops: 0.82, coord: 0.90, mro: 0.45, swap: 0.38 },
      mod:  { ops: 0.94, coord: 0.97, mro: 0.76, swap: 0.84 },
      chokepoint: null, deps: ["wind_grid", "water_mains", "prefab_build"],
      desc: "Residential housing stock & urban land base (largest domestic wealth sector). Sensitive to LVT capitalization & CRE rezoning."
    },
    {
      id: "oxcam_rd", name: "OxCam Science & Pharma R&D", short: "R&D / Bio", sic: "SIC M",
      q: 1, r: 1, icon: "🧬", gva: 10.2, wf: 11.0, mroShare: 0.06, hazard: 0.0020, stormSens: 1.1,
      sota: { ops: 0.80, coord: 0.86, mro: 0.65, swap: 0.65 },
      mod:  { ops: 0.92, coord: 0.95, mro: 0.86, swap: 0.90 },
      chokepoint: "CHIPS", deps: ["compute_ai", "wind_grid"],
      desc: "Chip architecture, AI labs, life sciences & wet-lab discovery driving frontier export competitiveness."
    },
    {
      id: "nhs_care", name: "NHS Clinical & Bedside Care", short: "Health/Care", sic: "SIC Q",
      q: -1, r: 1, icon: "🏥", gva: 8.5, wf: 13.5, mroShare: 0.06, hazard: 0.0019, stormSens: 1.6,
      sota: { ops: 0.45, coord: 0.85, mro: 0.42, swap: 0.35 },
      mod:  { ops: 0.70, coord: 0.95, mro: 0.68, swap: 0.84 },
      chokepoint: "APIS", deps: ["wind_grid", "water_mains", "port_trade"],
      desc: "AI diagnostics & hospital logistics (85-95%), paired with human bedside empathy & trauma care. Relies on pharmaceutical APIs."
    },
    {
      id: "edu_mentor", name: "Universities & Youth Mentoring", short: "Education", sic: "SIC P",
      q: -2, r: 1, icon: "🎓", gva: 5.5, wf: 8.5, mroShare: 0.05, hazard: 0.0015, stormSens: 1.2,
      sota: { ops: 0.58, coord: 0.85, mro: 0.55, swap: 0.45 },
      mod:  { ops: 0.78, coord: 0.92, mro: 0.75, swap: 0.86 },
      chokepoint: "CHIPS", deps: ["compute_ai", "housing_re"],
      desc: "AI personalized tutoring paired with human coaches, child safeguarding & community mentorship."
    },
    {
      id: "culture_hosp", name: "Live Culture, Sport & Hospitality", short: "Authenticity", sic: "SIC R/I",
      q: 2, r: 0, icon: "🎭", gva: 5.0, wf: 10.5, mroShare: 0.05, hazard: 0.0017, stormSens: 1.3,
      sota: { ops: 0.68, coord: 0.88, mro: 0.50, swap: 0.48 },
      mod:  { ops: 0.86, coord: 0.95, mro: 0.74, swap: 0.88 },
      chokepoint: null, deps: ["housing_re", "freight_rail"],
      desc: "The Chess Paradox hub: Verified-human live sport, music, theater & craft pubs thriving under Proof-of-Humanity."
    },
    {
      id: "sovereign_gov", name: "Westminster Assembly & Deterrence", short: "Sovereignty", sic: "SIC O",
      q: -1, r: 2, icon: "⚖", gva: 4.5, wf: 6.5, mroShare: 0.06, hazard: 0.0015, stormSens: 1.5,
      sota: { ops: 0.35, coord: 0.52, mro: 0.40, swap: 0.32 },
      mod:  { ops: 0.60, coord: 0.68, mro: 0.65, swap: 0.78 },
      chokepoint: "CHIPS", deps: ["compute_ai", "wind_grid"],
      desc: "Constitutional Citizen Assembly, judiciary, Peelian policing by consent, fiduciary AI bonding & defense command brakes."
    },
    {
      id: "civic_home", name: "Household & Civic Commons", short: "Family/Civic", sic: "SIC T/S",
      q: 0, r: 2, icon: "❤", gva: 1.5, wf: 3.3, mroShare: 0.04, hazard: 0.0014, stormSens: 1.2,
      sota: { ops: 0.45, coord: 0.75, mro: 0.45, swap: 0.45 },
      mod:  { ops: 0.72, coord: 0.90, mro: 0.72, swap: 0.85 },
      chokepoint: null, deps: ["housing_re", "water_mains", "nhs_care"],
      desc: "Unpaid household care & civic commons. AI erases domestic drudgery while time-abundant families reclaim child & elder care."
    }
  ];

  // External AI-Trading World Regions (rendered around map perimeter)
  const EXTERNAL_REGIONS = [
    { id: "east_asia", name: "East Asia Fab Hub", x: 825, y: 115, supplies: "78% CHIPS · 48% GOES", targetTile: "port_trade" },
    { id: "eurasia", name: "Eurasia Midstream", x: 825, y: 310, supplies: "84% RARE EARTH · 58% APIS", targetTile: "port_trade" },
    { id: "allied", name: "Allied Bloc (US/EU/AU)", x: 105, y: 465, supplies: "Friendshoring · Energy · Ag", targetTile: "freight_rail" },
  ];

  const PRESETS = {
    optimum: {
      name: "Constitutional Human-Centered AI Republic",
      desc: "Balanced full-stack optimum: Modular Redesign + targeted 3% MRO crew, 99.0% AI accuracy with Full Verification & Multi-Model Diversity, 18% corp tax, 9% LVT + Managed Bank Bridge, Citizen SWF (95%), ATP clearing, Friendshoring + Recycling, and 90% Proof-of-Humanity & Constitutional Assembly.",
      targetAuto: 97, infra: "modular_redesign", targeted: true, scrap: false,
      aiAccuracy: 99.0, aiVerify: "full_stack",
      corpTax: 18, eliteTax: 25, lvt: 9, vat: 22, swfTarget: 95, bankBridge: true,
      protocol: "ai_clearinghouse_mwh_flop", resilience: "friendshoring_circular",
      poh: 90, constAssembly: 90
    },
    mro_cliff: {
      name: "Drop-in 0% Humans (MRO Cliff)",
      desc: "Pushes Legacy SOTA infrastructure straight to 100% AI / 0% humans under an unconstrained single-vendor monoculture—exposing cascading unstructured MRO blackouts and AI breakage.",
      targetAuto: 100, infra: "legacy_sota", targeted: false, scrap: false,
      aiAccuracy: 98.5, aiVerify: "monoculture",
      corpTax: 25, eliteTax: 42, lvt: 0, vat: 14, swfTarget: 0, bankBridge: false,
      protocol: "sovereign_fiat_fx", resilience: "jit_status_quo",
      poh: 20, constAssembly: 20
    },
    greenfield_scrap: {
      name: "Greenfield 0% Scrap-and-Replace",
      desc: "Replaces human field repair with automated robot-native module swapping at 0% humans. Holds peacetime Gross GDP with hardware interlocks, but pays a ~50% CapEx 'Scrap Tax' and burns 2.35× hardware under embargoes.",
      targetAuto: 100, infra: "greenfield_robot_native", targeted: true, scrap: true,
      aiAccuracy: 99.0, aiVerify: "interlocks",
      corpTax: 18, eliteTax: 25, lvt: 9, vat: 22, swfTarget: 80, bankBridge: true,
      protocol: "ai_clearinghouse_mwh_flop", resilience: "jit_status_quo",
      poh: 50, constAssembly: 50
    },
    naive_tax: {
      name: "Naive 60% AI Profit Tax (Bond Crash)",
      desc: "Attempts to fund a fixed real UBI floor by taxing mobile AI corporate profits at 60% (vs. 18% rivals) and elite crews at 55%—triggering capital flight, profit shifting, brain drain, and a sovereign bond spiral.",
      targetAuto: 97, infra: "modular_redesign", targeted: true, scrap: false,
      aiAccuracy: 99.0, aiVerify: "interlocks",
      corpTax: 60, eliteTax: 55, lvt: 2, vat: 14, swfTarget: 0, bankBridge: false,
      protocol: "sovereign_fiat_fx", resilience: "jit_status_quo",
      poh: 20, constAssembly: 25
    },
    fast_lvt: {
      name: "Fast LVT Without Bank Bridge",
      desc: "Same strong macro, verification, SWF, and trade architecture as the Optimum—except 9% Land Value Tax is phased in over 3 years without the Managed Bank Bridge (no LVT deferral or dividend mortgage refi), stress-testing commercial bank CET1.",
      targetAuto: 97, infra: "modular_redesign", targeted: true, scrap: false,
      aiAccuracy: 99.0, aiVerify: "full_stack",
      corpTax: 18, eliteTax: 25, lvt: 9, vat: 22, swfTarget: 90, bankBridge: false,
      protocol: "ai_clearinghouse_mwh_flop", resilience: "friendshoring_circular",
      poh: 80, constAssembly: 80
    },
    laissez_faire: {
      name: "Laissez-Faire Techno-Oligarchy",
      desc: "High-efficiency modular AI automation with 0% Citizen SWF, 0% LVT, weak Proof-of-Humanity (15%), minimal Constitutional Assembly (10%), and single-vendor monoculture—producing high Gross GDP alongside extreme Gini, cyber fragility, and legitimacy collapse.",
      targetAuto: 97, infra: "modular_redesign", targeted: true, scrap: false,
      aiAccuracy: 98.8, aiVerify: "interlocks",
      corpTax: 25, eliteTax: 42, lvt: 0, vat: 12, swfTarget: 0, bankBridge: false,
      protocol: "sovereign_fiat_fx", resilience: "jit_status_quo",
      poh: 15, constAssembly: 10
    }
  };

  function logistic(t, mid, k) {
    return 1 / (1 + Math.exp(-k * (t - mid)));
  }

  class Simulation {
    constructor(presetKey = "optimum", nationId = "uk") {
      this.nationId = (window.AutoPlanetNations && window.AutoPlanetNations[nationId]) ? nationId : "uk";
      this.nation = (window.AutoPlanetNations && window.AutoPlanetNations[this.nationId]) || null;
      this.config = { ...PRESETS[presetKey] };
      this.reset();
    }

    getNation() {
      if (window.AutoPlanetNations && window.AutoPlanetNations[this.nationId]) {
        return window.AutoPlanetNations[this.nationId];
      }
      return {
        id: "uk", flag: "🇬🇧", name: "United Kingdom", shortName: "UK",
        tagline: "UK-Archetype Sovereign AI Economy",
        mapTitle: "SOVEREIGN REGION: UNITED KINGDOM ARCHETYPE (18 SIC DISTRICTS)",
        stormName: "Storm Arwen",
        stormMsg: "⚡ STORM ARWEN GALE: Overhead HV grid & water main T4 fault rates surged 5×!",
        initDebtToGdp: 100.0, baseGiltYield: 4.20, bondCushion: 1.0,
        initSwfEquity: 0.02, domCapitalInit: 1.0, techFrontierInit: 1.0,
        initCet1Bn: 470.0, initRwaBn: 3120.0, resMortgageBn: 1750.0, creLoansBn: 250.0,
        refiStressMult: 1.0, lvtShockMult: 1.0,
        hazardMult: 1.0, bypassCapMult: 1.0, sotaBoost: 0.0,
        initGini: 0.350, initDemLev: 72.0, initLegitimacy: 74.0,
        chokepoints: {
          CHIPS: { dom: 0.00, ea: 0.78, eu: 0.04, al: 0.18 },
          RARE_EARTH: { dom: 0.00, ea: 0.08, eu: 0.84, al: 0.08 },
          GOES: { dom: 0.10, ea: 0.48, eu: 0.17, al: 0.25 },
          APIS: { dom: 0.15, ea: 0.10, eu: 0.58, al: 0.17 },
        },
        externalRegions: EXTERNAL_REGIONS,
        tileLabels: {}, gvaMult: {},
      };
    }

    getTiles() {
      const n = this.getNation();
      const raw = TILE_DEFS.map(td => {
        const lbl = (n.tileLabels && n.tileLabels[td.id]) || {};
        const explicit = n.gvaShares && typeof n.gvaShares[td.id] === "number" ? n.gvaShares[td.id] : td.gva;
        return { ...td, name: lbl.name || td.name, short: lbl.short || td.short, _rawGva: explicit };
      });
      const sum = raw.reduce((a, b) => a + b._rawGva, 0);
      return raw.map(td => ({ ...td, gva: (td._rawGva / sum) * 100.0 }));
    }

    getExternalRegions() {
      const n = this.getNation();
      return n.externalRegions || EXTERNAL_REGIONS;
    }

    setNation(nationId) {
      if (window.AutoPlanetNations && window.AutoPlanetNations[nationId]) {
        this.nationId = nationId;
        this.nation = window.AutoPlanetNations[nationId];
        this.reset();
      }
    }

    reset() {
      const n = this.getNation();
      this.nation = n;
      this.turn = 0;            // 1 turn = 1 quarter (0..60 => 2026 Q1 -> 2041 Q1)
      this.maxTurns = 60;
      this.endlessMode = false;
      this.shocks = {
        stormTurns: 0,
        chipEmbargoTurns: 0,
        dualFlashpointTurns: 0,
        cyberTurns: 0,
      };
      const initCet1Ratio = (n.initCet1Bn / n.initRwaBn) * 100.0;
      this.metrics = {
        minCet1: initCet1Ratio,
        minGrossGdp: 100.0,
        maxDebtToGdp: n.initDebtToGdp,
        maxNegEq: 1.5,
        shocksInjected: 0,
      };
      this.tileOverrides = {};  // tileId -> "auto" | "boost" | "zero"

      // Tile physical states
      this.tiles = {};
      for (const td of TILE_DEFS) {
        this.tiles[td.id] = {
          healthy: 1.0,
          mroBacklog: 0.0,
          corridorSat: 0.0,
          output: 1.0,
          aiCovOps: td.sota.ops,
          aiCovCoord: td.sota.coord,
          aiCovMro: td.sota.mro,
          humanShare: 1.0,
          aiBreakPct: 0.0,
        };
      }

      // Chokepoint stockpiles (months of baseline demand)
      const initBuf = this.config.resilience === "strategic_stockpile_18m" ? 18.0
        : this.config.resilience === "jit_status_quo" ? 2.5 : 12.0;
      const ncp = n.chokepoints;
      this.chokepoints = {
        CHIPS:      { stock: initBuf, health: 1.0, ...ncp.CHIPS, turnRate: 0.25, recycleMax: 0.12, buildYrs: 4.5 },
        RARE_EARTH: { stock: initBuf, health: 1.0, ...ncp.RARE_EARTH, turnRate: 0.16, recycleMax: 0.62, buildYrs: 7.0 },
        GOES:       { stock: initBuf, health: 1.0, ...ncp.GOES, turnRate: 0.11, recycleMax: 0.45, buildYrs: 4.0 },
        APIS:       { stock: initBuf, health: 1.0, ...ncp.APIS, turnRate: 0.85, recycleMax: 0.05, buildYrs: 3.5 },
      };

      // Macro, Fiscal, Banking & Legitimacy States (Localized Sovereign Baselines)
      this.state = {
        year: 2026, quarter: 1,
        autoProgress: 0.0,
        grossGdp: 100.0,
        netGdpRel: 100.0,
        capexShare: 17.5,
        rcls97: 100.0,
        gini: n.initGini,
        debtToGdp: n.initDebtToGdp,
        debtAbs: n.initDebtToGdp,
        giltYield: n.baseGiltYield,
        domCapital: n.domCapitalInit,
        techFrontier: n.techFrontierInit,
        rivalFrontier: 1.0,
        swfEquity: n.initSwfEquity,
        eliteRetention: 1.0,
        cet1Bn: n.initCet1Bn,
        rwaBn: n.initRwaBn,
        cet1Ratio: initCet1Ratio,
        resMortgageBn: n.resMortgageBn,
        creLoansBn: n.creLoansBn,
        housePriceIdx: 100.0,
        negEquityPct: 1.5,
        unpaidCareIdx: 100.0,
        voluntaryAuthPct: 0.0,
        essentialMroPct: 7.3,
        stewardsPct: 1.5,
        liberatedPct: 0.0,
        activeHumansPct: 100.0,
        demLeverage: n.initDemLev,
        legitimacy: n.initLegitimacy,
        crisisRiskYr: 1.2,
      };

      this.history = {
        grossGdp: [100.0],
        netGdpRel: [100.0],
        rcls97: [100.0],
        legitimacy: [n.initLegitimacy],
        debtToGdp: [n.initDebtToGdp],
        cet1Ratio: [initCet1Ratio],
      };

      this.events = [];
      this.logEvent("info", "2026 Q1", `[${n.flag} ${n.name}] Initialized: ${this.config.name || "Custom Architecture"}.`);
    }

    applyPreset(key) {
      if (!PRESETS[key]) return;
      this.config = { ...PRESETS[key] };
      this.reset();
    }

    logEvent(level, dateStr, msg) {
      this.events.unshift({ level, dateStr, msg });
      if (this.events.length > 40) this.events.pop();
    }

    injectShock(type) {
      this.metrics.shocksInjected += 1;
      const ds = `${this.state.year} Q${this.state.quarter}`;
      const n = this.getNation();
      if (type === "storm") {
        this.shocks.stormTurns = 2;
        this.logEvent("warn", ds, n.stormMsg);
      } else if (type === "chips") {
        this.shocks.chipEmbargoTurns = 8;
        this.logEvent("bad", ds, "🔥 LEADING-EDGE CHIP EMBARGO (24 Mo): 95% cutoff on imported AI GPUs!");
      } else if (type === "dual") {
        this.shocks.dualFlashpointTurns = 8;
        this.logEvent("bad", ds, "⚠ DUAL-REGION FLASHPOINT (24 Mo): East Asia 90% + Eurasia 85% + Allied 20% rationing!");
      } else if (type === "cyber") {
        this.shocks.cyberTurns = 2;
        const vMode = this.config.aiVerify || "full_stack";
        const blast = vMode === "full_stack" ? "24% (contained by Multi-Model Diversity)" : "85% (Monoculture blast!)";
        this.logEvent("bad", ds, `🐛 CORRELATED AI BUG / CYBERATTACK (6 Mo): Faulty weight update & zero-day hit! Blast share: ${blast}.`);
      }
    }

    getCoverage(td) {
      const inf = this.config.infra;
      const n = this.getNation();
      const b = n.sotaBoost || 0;
      const bm = n.bypassCapMult || 1.0;
      const cl = v => Math.max(0.10, Math.min(0.996, v));
      if (inf === "legacy_sota") {
        return {
          ops: cl(td.sota.ops + b * 0.5),
          coord: cl(td.sota.coord + b * 0.4),
          mro: cl(td.sota.mro + b * 0.6),
          swap: cl(td.sota.swap + b * 0.6),
          bypassCap: 0.08 * bm,
        };
      }
      if (inf === "modular_redesign") {
        return {
          ops: cl(td.mod.ops + b * 0.3),
          coord: cl(td.mod.coord + b * 0.2),
          mro: cl(td.mod.mro + b * 0.5),
          swap: cl(td.mod.swap + b * 0.4),
          bypassCap: 0.32 * bm,
        };
      }
      if (inf === "greenfield_robot_native") {
        return {
          ops: cl(td.mod.ops + 0.55 * (1 - td.mod.ops) + b * 0.15),
          coord: cl(td.mod.coord + 0.55 * (1 - td.mod.coord) + b * 0.15),
          mro: cl(td.mod.mro + 0.30 * (1 - td.mod.mro) + b * 0.25),
          swap: cl(td.mod.swap + 0.82 * (1 - td.mod.swap) + b * 0.15),
          bypassCap: 2.5 * bm,
        };
      }
      // frontier_vla
      return {
        ops: cl(td.mod.ops + 0.78 * (1 - td.mod.ops) + b * 0.1),
        coord: cl(td.mod.coord + 0.75 * (1 - td.mod.coord) + b * 0.1),
        mro: cl(td.mod.mro + 0.72 * (1 - td.mod.mro) + b * 0.15),
        swap: cl(td.mod.swap + 0.92 * (1 - td.mod.swap) + b * 0.1),
        bypassCap: 4.0 * bm,
      };
    }

    stepQuarter() {
      this.turn += 1;
      const dt = 0.25;
      const t = this.turn * dt;
      this.state.year = 2026 + Math.floor(this.turn / 4);
      this.state.quarter = (this.turn % 4) + 1;
      const ds = `${this.state.year} Q${this.state.quarter}`;
      const cfg = this.config;
      const n = this.getNation();
      const activeTiles = this.getTiles();

      // S-curve automation diffusion toward targetAuto
      const rawCurve = (logistic(t, 5.2, 0.62) - logistic(0, 5.2, 0.62)) / (logistic(15, 5.2, 0.62) - logistic(0, 5.2, 0.62));
      const autoProg = Math.max(0, Math.min(1, rawCurve));
      this.state.autoProgress = autoProg;
      const targetAutoFrac = cfg.targetAuto / 100.0;
      const effAuto = autoProg * targetAutoFrac;
      const remHumanGlobal = 1.0 - effAuto;

      // Active shock flags
      const isStorm = this.shocks.stormTurns > 0 || (this.state.quarter === 1 && Math.random() < 0.16);
      const isChipCut = this.shocks.chipEmbargoTurns > 0;
      const isDualCut = this.shocks.dualFlashpointTurns > 0;
      const isCyber = this.shocks.cyberTurns > 0;
      if (this.shocks.stormTurns > 0) this.shocks.stormTurns--;
      if (this.shocks.chipEmbargoTurns > 0) this.shocks.chipEmbargoTurns--;
      if (this.shocks.dualFlashpointTurns > 0) this.shocks.dualFlashpointTurns--;
      if (this.shocks.cyberTurns > 0) this.shocks.cyberTurns--;

      // AI Operational Accuracy, Verification & Correlated Monoculture Risk
      const rawAiErr = Math.max(0.0, 1.0 - ((cfg.aiAccuracy ?? 99.0) / 100.0));
      const vMode = cfg.aiVerify || "full_stack";
      const interlockBlock = vMode === "full_stack" ? 0.90 : (vMode === "interlocks" ? 0.82 : 0.05);
      const divCatch = vMode === "full_stack" ? 0.72 : (vMode === "interlocks" ? 0.15 : 0.00);
      const monoShare = vMode === "full_stack" ? 0.24 : (vMode === "interlocks" ? 0.80 : 0.85);
      const auditCatch = vMode === "full_stack" ? 0.80 : (vMode === "interlocks" ? 0.35 : 0.00);
      const verifyCapex = vMode === "full_stack" ? 0.018 : (vMode === "interlocks" ? 0.009 : 0.0);

      const effSoftErr = rawAiErr * (1.0 - divCatch) * (1.0 - 0.65 * auditCatch) * effAuto;
      const effPhysErr = rawAiErr * (1.0 - interlockBlock) * (1.0 - divCatch) * (1.0 - 0.35 * auditCatch) * effAuto;
      const cyberHit = isCyber ? monoShare * 0.76 * Math.max(0.25, effAuto) : 0.0;
      const cyberPhysBurst = cyberHit * 0.28 * (1.0 - interlockBlock);

      // ---------------------------------------------------------------------
      // LAYER 1: CHOKEPOINTS & TRADE PROTOCOL
      // ---------------------------------------------------------------------
      const hardwareBurn = cfg.scrap ? 2.35 : 1.0;
      const resId = cfg.resilience;
      const friendBoost = resId === "friendshoring_circular" ? 0.45 : (resId === "domestic_autarky_reshoring" ? 0.25 : (resId === "strategic_stockpile_18m" ? 0.10 : 0.0));
      const recDeploy = resId === "friendshoring_circular" ? 0.90 : (resId === "domestic_autarky_reshoring" ? 0.75 : (resId === "strategic_stockpile_18m" ? 0.15 : 0.0));
      const targetBuf = resId === "strategic_stockpile_18m" ? 18.0 : (resId === "jit_status_quo" ? 2.5 : 12.0);
      const proto = cfg.protocol;
      const protoVatCap = proto === "ai_clearinghouse_mwh_flop" ? 0.97 : (proto === "bilateral_barter_swaps" ? 0.92 : 0.82);
      const protoTxDrag = proto === "ai_clearinghouse_mwh_flop" ? 0.003 : (proto === "bilateral_barter_swaps" ? 0.042 : 0.008);
      const protoFreeze = (isChipCut || isDualCut) ? (proto === "sovereign_fiat_fx" ? 0.15 : 0.02) : 0.0;

      let reshoringCapex = 0.0;
      for (const [cpId, cp] of Object.entries(this.chokepoints)) {
        const burn = cpId === "APIS" ? 1.0 : hardwareBurn;
        const qDemand = 3.0 * burn; // 3 months per quarter

        let ea = cp.ea, eu = cp.eu, al = cp.al;
        const domBase = cp.dom || 0.0;
        if (friendBoost > 0) {
          const sEa = Math.max(0, ea - 0.25) * friendBoost;
          const sEu = Math.max(0, eu - 0.20) * friendBoost;
          ea -= sEa; eu -= sEu; al += (sEa + sEu);
        }
        const recSup = cp.recycleMax * recDeploy * qDemand;
        let reshoreSup = 0;
        if (resId === "domestic_autarky_reshoring") {
          const gap = Math.max(0, 1 - domBase);
          if (t < cp.buildYrs) reshoringCapex += 0.009 * gap;
          else reshoreSup = 0.75 * gap * Math.min(1, (t - cp.buildYrs) / 1.5) * qDemand;
        }

        let eaM = 1, euM = 1, alM = 1;
        if (isChipCut && cpId === "CHIPS") { eaM = 0.05; euM = 0.05; alM = 0.05; }
        if (isDualCut) { eaM = Math.min(eaM, 0.10); euM = Math.min(euM, 0.15); alM = Math.min(alM, 0.80); }

        const foreignAvail = (ea * eaM + eu * euM + al * alM) * (1 - protoFreeze) * 1.12;
        const inflow = Math.min(qDemand * 1.25, domBase * qDemand + recSup + reshoreSup + foreignAvail * qDemand);

        // Obsolescence & stockpile update
        const obsol = cpId === "CHIPS" ? 0.045 : (cpId === "APIS" ? 0.06 : 0.002);
        cp.stock = Math.max(0, cp.stock * (1 - obsol));
        const avail = inflow + cp.stock;
        const supplied = Math.min(qDemand, avail);
        if (inflow < qDemand) cp.stock = Math.max(0, cp.stock - (qDemand - inflow));
        else cp.stock = Math.min(targetBuf, cp.stock + (inflow - qDemand));

        const qTurn = Math.min(0.50, (cp.turnRate * dt) * burn);
        const fulfill = supplied / Math.max(1e-5, qDemand);
        if (fulfill < 1.0) cp.health = Math.max(0.08, cp.health - qTurn * (1 - fulfill));
        else cp.health = Math.min(1.0, cp.health + qTurn * 1.35 * (1 - cp.health));
      }

      // ---------------------------------------------------------------------
      // LAYER 2: 18 HEX TILES (MRO WALL & SCRAP-AND-REPLACE)
      // ---------------------------------------------------------------------
      // Elite 3% crew brain drain coupling
      const eliteTaxGap = Math.max(0, (cfg.eliteTax / 100) - 0.20);
      const targetRet = Math.max(0.25, 1.0 - 1.35 * (0.20 + 0.80 * autoProg) * Math.max(0, eliteTaxGap - 0.06));
      this.state.eliteRetention += (targetRet - this.state.eliteRetention) * 0.35 * dt;

      let totalScrapCapexShare = 0.0;
      let totalAiBreakage = 0.0;
      let totalGvaOut = 0.0;
      let sumGva = 0.0;

      for (const td of activeTiles) {
        const st = this.tiles[td.id];
        const cov = this.getCoverage(td);
        st.aiCovOps = cov.ops;
        st.aiCovCoord = cov.coord;
        st.aiCovMro = cov.mro;

        // Determine tile human staffing (global policy vs per-tile override)
        const ov = this.tileOverrides[td.id] || "auto";
        let tileHumanMro = remHumanGlobal;
        let tileHumanOps = remHumanGlobal;
        if (cfg.targeted && remHumanGlobal > 0.001) {
          // Targeted skeleton crew concentrates humans into un-automatable MRO first!
          const mroBoost = Math.min(1.0, (remHumanGlobal / 0.03) * this.state.eliteRetention);
          tileHumanMro = mroBoost;
          tileHumanOps = Math.min(1.0, remHumanGlobal * 2.5);
        } else {
          tileHumanMro = remHumanGlobal * this.state.eliteRetention;
        }
        if (ov === "boost") { tileHumanMro = 1.0; tileHumanOps = Math.max(0.5, tileHumanOps); }
        if (ov === "zero") { tileHumanMro = 0.0; tileHumanOps = 0.0; }
        st.humanShare = tileHumanMro;

        // Quarterly faults = natural wear + AI-induced physical breakage ("AI breaking things")
        const stress = 1.0 + 0.45 * (1.0 - st.healthy);
        const stormMult = isStorm ? (1.0 + (td.stormSens - 1.0) * 0.32) : 1.0;
        const natFail = Math.min(0.35, st.healthy * td.hazard * n.hazardMult * 90 * stress * stormMult);
        const physSens = 0.45 + td.mroShare * 4.5;
        const aiBreakFail = Math.min(0.35, st.healthy * (effPhysErr * 16.5 * physSens + cyberPhysBurst * physSens));
        const qFail = Math.min(st.healthy, natFail + aiBreakFail);
        st.aiBreakPct = (aiBreakFail / Math.max(1e-5, qFail)) * 100.0;
        totalAiBreakage += aiBreakFail * (td.gva / 100.0);
        st.healthy = Math.max(0.0, st.healthy - qFail);

        const effMroCov = (isStorm ? cov.mro * 0.72 : cov.mro) * (1.0 - 0.75 * cyberHit) * Math.max(0.40, 1.0 - 3.0 * effSoftErr);
        const aiRep = qFail * effMroCov;
        const nonAi = qFail * (1 - effMroCov);

        // AI repairs its share immediately (if compute/chokepoints hold)
        const cpFactor = td.chokepoint ? this.chokepoints[td.chokepoint].health : 1.0;
        st.healthy = Math.min(1.0, st.healthy + aiRep * (0.35 + 0.65 * cpFactor));

        if (cfg.scrap) {
          // Automated Scrap-and-Replace with strict slot conservation + finite bypass corridors
          const swappable = nonAi * cov.swap;
          const unswappable = nonAi * (1 - cov.swap);
          const bypassRoom = Math.max(0, cov.bypassCap - st.corridorSat);
          const bypassed = Math.min(unswappable, bypassRoom);
          st.corridorSat = Math.min(cov.bypassCap, st.corridorSat + bypassed);
          const swappedTotal = (swappable + bypassed) * (0.25 + 0.75 * cpFactor);
          st.healthy = Math.min(1.0, st.healthy + swappedTotal);
          st.mroBacklog += (unswappable - bypassed) + (swappable + bypassed - swappedTotal);
          // Once supply chains recover, swap robots can clear swappable backlog (not dead un-swappable slots)
          const autoSwapClear = Math.min(st.mroBacklog * cov.swap, 0.22 * cpFactor);
          st.mroBacklog = Math.max(0, st.mroBacklog - autoSwapClear);
          st.healthy = Math.min(1.0, st.healthy + autoSwapClear);
          // Scrap Tax (~3.8x repair multiplier)
          totalScrapCapexShare += ((swappedTotal + autoSwapClear) * (td.gva / 100)) * 2.9;
        } else {
          st.mroBacklog += nonAi;
        }

        // Human MRO clears remaining backlog (with 1.9x AI wrench-time multiplier!)
        const humanMroCap = td.hazard * 90 * 1.35 * 1.90 * tileHumanMro * (0.35 + 0.65 * cpFactor);
        const hRep = Math.min(st.mroBacklog, humanMroCap);
        st.mroBacklog = Math.max(0, st.mroBacklog - hRep);
        st.healthy = Math.min(1.0, st.healthy + hRep);

        // Upstream Leontief dependency factor
        let depF = 1.0;
        for (const depId of td.deps) {
          if (this.tiles[depId]) depF = Math.min(depF, 0.25 + 0.75 * this.tiles[depId].output);
        }

        const opsEff = Math.min(1.0, cov.ops + tileHumanOps * 1.40);
        const coordEff = Math.min(1.0, cov.coord + tileHumanOps * 1.40);
        const softErrDrag = Math.min(0.48, effSoftErr * 2.8);
        const isDigitalHeavy = td.id === "compute_ai" || td.id === "city_finance" || td.id === "freight_rail" || td.id === "port_trade";
        const cyberOutage = cyberHit * (isDigitalHeavy ? 0.64 : 0.36);
        st.output = Math.max(0.01, Math.min(1.0, st.healthy * opsEff * coordEff * depF * (0.20 + 0.80 * cpFactor) * (1.0 - softErrDrag) * (1.0 - cyberOutage)));

        totalGvaOut += td.gva * st.output;
        sumGva += td.gva;
      }

      const physicalSupplyIdx = (totalGvaOut / sumGva) * 100.0;

      // ---------------------------------------------------------------------
      // LAYER 3: MACRO FISCAL, CAPITAL FLIGHT & SWF
      // ---------------------------------------------------------------------
      this.state.rivalFrontier *= (1 + 0.026 * dt);
      const corpGap = Math.max(0, (cfg.corpTax / 100) - 0.18);
      const crisisFlight = Math.max(0, (this.state.giltYield / 100 - 0.075) * 1.4);
      const flightRate = 0.38 * Math.pow(corpGap, 1.35) * (0.25 + 0.75 * effAuto) + crisisFlight;
      this.state.domCapital = Math.max(0.30, Math.min(1.75, this.state.domCapital * (1 + (0.028 - flightRate) * dt)));
      this.state.techFrontier *= (1 + 0.025 * dt);

      // Early SWF seeding (target scaled by cfg.swfTarget)
      const swfCap = 0.40 * (cfg.swfTarget / 100);
      if (this.state.swfEquity < swfCap) {
        this.state.swfEquity = Math.min(swfCap, this.state.swfEquity + 0.032 * dt);
      }

      const grossGdp = physicalSupplyIdx * Math.pow(this.state.domCapital / n.domCapitalInit, 0.55) * Math.pow(this.state.techFrontier / n.techFrontierInit, 0.70) * (1 - protoTxDrag);
      const insResCost = resId === "friendshoring_circular" ? 0.022 : (resId === "strategic_stockpile_18m" ? 0.014 : (resId === "domestic_autarky_reshoring" ? 0.032 : 0.0));
      const scrapAdd = cfg.scrap ? Math.min(0.32, 0.24 * effAuto + totalScrapCapexShare * 4.0) : (0.009 * effAuto);
      const aiDamageCapex = Math.min(0.18, totalAiBreakage * 2.2) + verifyCapex * effAuto;
      const totalCapexShare = 0.175 + scrapAdd + insResCost + reshoringCapex + aiDamageCapex;
      const netGdpRel = Math.max(0, (grossGdp * (1 - totalCapexShare)) / 82.5 * 100.0);

      // Revenues & Deficit (calibrated to each nation's official labor share of GDP)
      const baseLegLabor = Math.max(0.30, (n.laborShare || 0.54) - 0.03);
      const legLabor = baseLegLabor * (1 - effAuto);
      const eliteLabor = 0.03 + 0.08 * effAuto * this.state.eliteRetention;
      const capShare = 1.0 - legLabor - eliteLabor;
      const taxableProf = 0.55 / (1 + 3.5 * corpGap * (0.3 + 0.7 * effAuto));

      const policyRamp = Math.min(1.0, t / (cfg.bankBridge ? 6.0 : 3.0));
      const swfDiv = this.state.swfEquity * 100 * Math.pow(this.state.rivalFrontier, 1.15) * (0.46 + 0.42 * effAuto) * 0.42;

      const revPayroll = grossGdp * (legLabor * 0.375 + eliteLabor * (cfg.eliteTax / 100));
      const revCorp = grossGdp * capShare * taxableProf * (cfg.corpTax / 100);
      const revLvt = grossGdp * (cfg.lvt / 100) * policyRamp;
      const revTolls = grossGdp * (cfg.lvt > 4 ? 0.05 : 0.02) * policyRamp;
      const revOther = grossGdp * 0.048 * (1 - 0.45 * effAuto);

      const coreGov = grossGdp * (0.21 - 0.015 * effAuto);
      const debtInt = this.state.debtAbs * (this.state.giltYield / 100);
      const afterTaxLeg = grossGdp * legLabor * 0.625;
      const afterTaxElite = grossGdp * eliteLabor * (1 - cfg.eliteTax / 100);
      const privCons = grossGdp * capShare * (1 - taxableProf * (cfg.corpTax / 100)) * 0.18;

      let ubi = grossGdp * 0.09;
      let hhCons = 0.90 * (afterTaxLeg + ubi + swfDiv) + 0.55 * afterTaxElite + privCons;
      const effVat = (0.12 + ((cfg.vat / 100) - 0.12) * policyRamp) * protoVatCap;
      let revVat = hhCons * effVat;
      let totRev = revPayroll + revCorp + revLvt + revTolls + revOther + revVat;

      if (cfg.corpTax >= 50) {
        // Populist fixed real UBI promise
        ubi = 9.0 + 23.0 * effAuto;
      } else if (cfg.lvt > 0 || cfg.swfTarget > 0) {
        ubi = Math.max(grossGdp * 0.09, totRev - coreGov - debtInt + 0.02 * grossGdp);
      }
      hhCons = 0.90 * (afterTaxLeg + ubi + swfDiv) + 0.55 * afterTaxElite + privCons;
      revVat = hhCons * effVat;
      totRev = revPayroll + revCorp + revLvt + revTolls + revOther + revVat;

      const deficit = (coreGov + debtInt + ubi) - totRev;
      this.state.debtAbs = Math.max(10, this.state.debtAbs + deficit * dt);
      const debtToGdp = (this.state.debtAbs / Math.max(5, grossGdp)) * 100.0;

      const debtThresh = Math.max(1.15, (n.initDebtToGdp / 100) + 0.15);
      const excDebt = Math.max(0, (debtToGdp / 100) - debtThresh);
      const excDef = Math.max(0, (deficit / Math.max(5, grossGdp)) - 0.045);
      const tgtYield = Math.min(18.0, Math.max(1.2, n.baseGiltYield - 0.4) + (4.5 * n.bondCushion) * Math.pow(excDebt, 1.35) + (28.0 * n.bondCushion) * Math.pow(excDef, 1.2));
      this.state.giltYield += (tgtYield - this.state.giltYield) * 0.50 * dt;

      // Two-Basket CPI & 97% Real Citizen Living Standard
      const pRepro = Math.max(0.45, 1 / (1 + 0.45 * effAuto * Math.pow(this.state.techFrontier, 0.7)));
      const commonsDamp = cfg.lvt >= 6 ? 0.42 : 0.95;
      const pScarce = 1.0 + (0.42 * effAuto + 0.30 * Math.max(0, hhCons / 62 - 0.85)) * commonsDamp;
      const cpi = 0.62 * pRepro + 0.38 * pScarce;
      const vatFactor = (1 + effVat) / 1.12;
      const rclsBase = (baseLegLabor * 0.625 + 0.09 + n.initSwfEquity * 0.46 * 0.42) * 100.0;
      const rcls97 = ((afterTaxLeg + ubi + swfDiv) / (cpi * vatFactor)) / Math.max(25, rclsBase) * 100.0;

      // ---------------------------------------------------------------------
      // LAYER 4: COMMERCIAL BANKING CET1 & REAL ESTATE COLLATERAL
      // ---------------------------------------------------------------------
      const lvtCapHit = ((cfg.lvt / 100) * policyRamp / 0.09) * 0.28 * n.lvtShockMult * (cfg.bankBridge ? 0.50 : 1.22);
      const rateHit = Math.max(0, (this.state.giltYield / 100 - n.baseGiltYield / 100) * 3.2);
      const incEff = Math.min(0.12, 0.55 * (rcls97 / 100 - 1.0));
      const tgtHpi = 100 * Math.max(0.35, 1 + incEff - lvtCapHit - rateHit - (cfg.lvt >= 6 ? 0.08 * effAuto : 0));
      this.state.housePriceIdx += (tgtHpi - this.state.housePriceIdx) * 1.10 * dt;
      const hpiDrop = Math.max(0, (100 - this.state.housePriceIdx) / 100);
      const negEq = Math.min(75, 1.5 + 145 * Math.pow(hpiDrop, 1.35));

      const incShort = Math.max(0, 0.92 - rcls97 / 100);
      const refiStress = cfg.bankBridge ? 0 : (0.45 * n.refiStressMult * effAuto * (0.35 + 0.65 * Math.min(1, hpiDrop * 2.5)));
      const lvtCash = cfg.bankBridge ? 0 : ((cfg.lvt / 100) * policyRamp * 1.4 * n.lvtShockMult);
      const annDef = Math.min(0.30, 0.004 + 0.24 * Math.pow(incShort, 1.2) + 0.65 * Math.max(0, this.state.giltYield / 100 - (n.baseGiltYield / 100 + 0.013)) + 0.11 * refiStress + 0.22 * lvtCash * (0.25 + 0.75 * hpiDrop));
      const resLgd = Math.min(0.55, 0.10 + 0.95 * hpiDrop);
      const defPrin = Math.min(this.state.resMortgageBn, this.state.resMortgageBn * annDef * dt);
      const qResLoss = defPrin * resLgd;
      this.state.resMortgageBn = Math.max(0, this.state.resMortgageBn - defPrin);

      const creDrop = 0.68 * effAuto * (cfg.bankBridge ? 0.45 : 0.85);
      const crePrin = Math.min(this.state.creLoansBn, this.state.creLoansBn * (0.01 + 0.28 * Math.pow(creDrop, 1.25)) * dt);
      const qCreLoss = crePrin * Math.min(0.68, 0.22 + 0.85 * creDrop);
      this.state.creLoansBn = Math.max(0, this.state.creLoansBn - crePrin);

      const preProv = (32 * dt) * Math.max(0.45, 1 - 0.32 * effAuto) * Math.max(0.35, 1 - 2.6 * annDef);
      const qAiFinLoss = (effSoftErr * 340.0 + cyberHit * 52.0 * (1.0 - 0.55 * auditCatch)) * dt;
      const netBank = preProv - (qResLoss + qCreLoss + qAiFinLoss);
      this.state.cet1Bn += (netBank > 0 && this.state.cet1Ratio > 13) ? netBank * 0.30 : netBank;
      const effRwa = Math.max(n.initRwaBn * 0.673, this.state.rwaBn * (1 + 0.85 * hpiDrop + 0.35 * creDrop));
      const cet1Ratio = (this.state.cet1Bn / effRwa) * 100.0;

      // ---------------------------------------------------------------------
      // LAYER 5: AUTHENTICITY ECONOMY & SOVEREIGN LEGITIMACY
      // ---------------------------------------------------------------------
      const poh = cfg.poh / 100;
      const constAsm = cfg.constAssembly / 100;
      const swfOwn = cfg.swfTarget / 100;
      const discPower = Math.max(0, (rcls97 - 45) / 80);
      const authFactor = discPower * 0.75 * (0.20 + 0.80 * poh) * (0.75 + 0.35 * constAsm);
      const volAuthPct = effAuto * Math.min(18, 18.5 * authFactor);

      const essMroPct = (1 - effAuto) * 7.3 + effAuto * (cfg.targetAuto === 100 ? 0.0 : 3.0 * this.state.eliteRetention);
      const stewPct = (1 - effAuto) * 1.5 + effAuto * (1.5 * constAsm);
      const activeHumans = (1 - effAuto) * 100 + effAuto * (essMroPct + stewPct + volAuthPct);
      const liberatedPct = Math.max(0, 100 - activeHumans);

      const unpaidCareIdx = 100 + 18 * effAuto + 34 * effAuto * Math.min(1.2, Math.max(0, (rcls97 - 40) / 75)) * (0.65 + 0.45 * constAsm);
      const gini = Math.max(0.24, Math.min(0.80, n.initGini + 0.40 * effAuto * (1 - 0.90 * swfOwn) + 0.14 * effAuto * Math.max(0, (90 - rcls97) / 65) - 0.06 * effAuto * swfOwn - 0.04 * (volAuthPct / 15)));

      const demLev = Math.max(5, Math.min(94, n.initDemLev * (1 - 0.88 * effAuto) + effAuto * (36 * swfOwn + 28 * constAsm + 18 * constAsm + 5 * (stewPct / 1.5))));
      const crisisRiskYr = Math.min(45, 0.8 + effAuto * (12 * Math.pow(1 - constAsm, 1.6) + 14 * Math.pow(Math.max(0, (75 - rcls97) / 50), 1.3) + 6 * (1 - constAsm) * (1 - swfOwn)));

      const matSc = Math.min(95, Math.max(0, (rcls97 / 125) * 95));
      const eqSc = Math.max(0, Math.min(95, (0.75 - gini) / 0.48 * 95));
      const safSc = Math.max(0, 96 - crisisRiskYr * 3.0 - effSoftErr * 360.0 - cyberHit * 26.0);
      const meanSc = Math.min(94, 32 * Math.min(1.15, rcls97 / 100) + 30 * Math.min(1, (volAuthPct / 13) * effAuto + (1 - effAuto) * 0.72) + 18 * Math.min(1, (unpaidCareIdx - 85) / 65) + 14 * constAsm);
      const legitimacy = Math.max(5, 0.25 * matSc + 0.25 * demLev + 0.20 * meanSc + 0.15 * eqSc + 0.15 * safSc);

      // Commit state snapshot
      Object.assign(this.state, {
        grossGdp, netGdpRel, capexShare: totalCapexShare * 100, rcls97, gini, debtToGdp,
        cet1Ratio, negEquityPct: negEq, unpaidCareIdx, voluntaryAuthPct: volAuthPct,
        essentialMroPct: essMroPct, stewardsPct: stewPct, liberatedPct,
        activeHumansPct: activeHumans, demLeverage: demLev, legitimacy, crisisRiskYr,
      });

      this.history.grossGdp.push(grossGdp);
      this.history.netGdpRel.push(netGdpRel);
      this.history.rcls97.push(rcls97);
      this.history.legitimacy.push(legitimacy);
      this.history.debtToGdp.push(debtToGdp);
      this.history.cet1Ratio.push(cet1Ratio);

      // Update run-wide extrema for Scorecard grading
      this.metrics.minCet1 = Math.min(this.metrics.minCet1, cet1Ratio);
      this.metrics.minGrossGdp = Math.min(this.metrics.minGrossGdp, grossGdp);
      this.metrics.maxDebtToGdp = Math.max(this.metrics.maxDebtToGdp, debtToGdp);
      this.metrics.maxNegEq = Math.max(this.metrics.maxNegEq, negEq);

      // Automated diagnostic alerts
      if (this.turn > 1) {
        if (cet1Ratio < 7.0 && this.history.cet1Ratio[this.turn - 1] >= 7.0) {
          this.logEvent("bad", ds, `🏦 BANK INSOLVENCY: UK CET1 fell to ${cet1Ratio.toFixed(1)}% (<7% BoE trigger)! Enable Managed Bank Bridge.`);
        } else if (debtToGdp > 180 && this.history.debtToGdp[this.turn - 1] <= 180) {
          this.logEvent("bad", ds, `📉 SOVEREIGN GILT CRISIS: Debt/GDP breached 180% (Yield ${this.state.giltYield.toFixed(1)}%)!`);
        } else if (grossGdp < 50 && this.history.grossGdp[this.turn - 1] >= 50) {
          this.logEvent("bad", ds, `⚠ SYSTEMIC COLLAPSE: Real GDP dropped below 50% due to MRO/chokepoint cascading failure!`);
        } else if (this.tiles.water_mains.corridorSat >= this.getCoverage(TILE_DEFS[6]).bypassCap * 0.95 && this.turn % 8 === 0) {
          this.logEvent("warn", ds, `🚧 CORRIDOR SATURATION: Legacy water bypass corridors near 100% full!`);
        } else if (this.turn === 24 && legitimacy > 80 && cet1Ratio > 11 && debtToGdp < 115) {
          this.logEvent("good", ds, `✅ MID-TRANSITION MILESTONE: Sovereign economy stable (GDP ${grossGdp.toFixed(0)}, CET1 ${cet1Ratio.toFixed(1)}%, Legit ${legitimacy.toFixed(0)}).`);
        }
      }
    }

    getScorecard() {
      const s = this.state;
      const m = this.metrics;
      const c = this.config;
      const clamp = (v, lo = 0, hi = 100) => Math.max(lo, Math.min(hi, v));

      // Pillar 1: Physical Uptime & MRO
      const avgTileOut = Object.values(this.tiles).reduce((a, t) => a + t.output, 0) / TILE_DEFS.length;
      const l1 = clamp(avgTileOut * 75 + Math.min(25, (m.minGrossGdp / 90) * 25));

      // Pillar 2: Capital Efficiency & Net GDP
      const capexPen = Math.max(0, (s.capexShare - 22) * 1.45);
      const l2 = clamp((s.netGdpRel / 145) * 95 + 5 - capexPen);

      // Pillar 3: Macro-Fiscal & Banking Solvency
      const n = this.getNation();
      const rclsPart = Math.min(40, (s.rcls97 / 120) * 40);
      const debtRef = Math.max(115, n.initDebtToGdp + 15);
      const debtPart = clamp(30 - Math.max(0, (m.maxDebtToGdp - debtRef) * 0.25), 0, 30);
      const cet1Part = m.minCet1 < 7.0 ? Math.max(0, 6 - (7.0 - m.minCet1) * 1.5)
        : (m.minCet1 < 10.5 ? 12 + ((m.minCet1 - 7.0) / 3.5) * 10 : 30);
      const l3 = clamp(rclsPart + debtPart + cet1Part);

      // Pillar 4: Geopolitical & Trade Resilience
      const minStock = Math.min(...Object.values(this.chokepoints).map(cp => cp.stock));
      const minHealth = Math.min(...Object.values(this.chokepoints).map(cp => cp.health));
      const protoBonus = c.protocol === "ai_clearinghouse_mwh_flop" ? 18 : (c.protocol === "bilateral_barter_swaps" ? 8 : 4);
      const burnPen = c.scrap ? 18 : 0;
      const l4 = clamp(minHealth * 52 + Math.min(30, (minStock / 12) * 30) + protoBonus - burnPen);

      // Pillar 5: Authenticity & Sovereign Legitimacy
      const l5 = clamp(s.legitimacy * 0.72 + Math.min(18, (s.voluntaryAuthPct / 12) * 18) + Math.min(10, ((s.unpaidCareIdx - 100) / 55) * 10));

      const total = Math.round(0.22 * l1 + 0.18 * l2 + 0.24 * l3 + 0.16 * l4 + 0.20 * l5);
      let grade = "F";
      if (total >= 88 && m.minCet1 >= 10.5 && s.grossGdp >= 110) grade = "S";
      else if (total >= 78 && m.minCet1 >= 7.0) grade = "A";
      else if (total >= 65) grade = "B";
      else if (total >= 50) grade = "C";
      else if (total >= 35) grade = "D";

      // Systemic failure caps (cannot earn high grade if banking, sovereign debt, or legitimacy fails)
      const rank = { S: 5, A: 4, B: 3, C: 2, D: 1, F: 0 };
      const byRank = ["F", "D", "C", "B", "A", "S"];
      const cap = maxG => { if (rank[grade] > rank[maxG]) grade = byRank[rank[maxG]]; };
      if (m.minCet1 < 7.0) cap("C");
      if (m.maxDebtToGdp > Math.max(250, n.initDebtToGdp + 90) || s.legitimacy < 35) cap("D");
      if (s.grossGdp < 35) cap("F");

      // Classify Outcome Regime
      let verdictTitle = "Mixed Transitional Equilibrium";
      if (s.grossGdp < 35) verdictTitle = "Physical MRO & Infrastructure Collapse";
      else if (m.maxDebtToGdp > 250) verdictTitle = "Sovereign Gilt & Capital-Flight Bankruptcy";
      else if (m.minCet1 < 7.0 && s.rcls97 > 95) verdictTitle = "Prosperous Macro, Systemic Banking Insolvency";
      else if (s.gini >= 0.65 || s.rcls97 < 60) verdictTitle = "Gilded Techno-Oligarchy (Legitimacy Failure)";
      else if (c.scrap && s.capexShare > 38) verdictTitle = "High-CapEx Scrap-Tax Technocracy";
      else if (grade === "S" || (total >= 85 && s.legitimacy >= 82)) verdictTitle = "Constitutional Human-Centered AI Republic";
      else if (s.legitimacy < 68) verdictTitle = "Passive Post-Labor Technocracy";

      // Generate concise diagnostic bullets
      const notes = [];
      if (s.grossGdp < 55) {
        notes.push({ level: "bad", text: `Physical MRO Wall breached (Gross GDP ${s.grossGdp.toFixed(1)}): removing humans from unstructured T4 field repair triggered cascading Leontief outages.` });
      } else if (c.scrap) {
        notes.push({ level: "warn", text: `Scrap-and-Replace Tax active (${s.capexShare.toFixed(1)}% CapEx → Net GDP ${s.netGdpRel.toFixed(1)}%) and 2.35× hardware burn leaves the economy acutely exposed to embargoes.` });
      } else {
        notes.push({ level: "good", text: `Modular Redesign + targeted ${s.essentialMroPct.toFixed(1)}% MRO crew held physical uptime at ${(avgTileOut * 100).toFixed(1)}% without Scrap-Tax CapEx drag.` });
      }

      if (m.minCet1 < 7.0) {
        notes.push({ level: "bad", text: `Banking Insolvency triggered (Min CET1 ${m.minCet1.toFixed(1)}% < 7.0% floor, Max NegEq ${m.maxNegEq.toFixed(1)}%). Enable Managed Bank Bridge (LVT deferral + dividend refi).` });
      } else if (m.maxDebtToGdp > Math.max(160, n.initDebtToGdp + 45) || s.giltYield > Math.max(8.5, n.baseGiltYield + 4.5)) {
        notes.push({ level: "bad", text: `Sovereign Bond Crisis (Peak Debt/GDP ${m.maxDebtToGdp.toFixed(0)}%, Yield ${s.giltYield.toFixed(2)}%): high mobile profit taxes or weak VAT/LVT eroded fiscal solvency.` });
      } else {
        notes.push({ level: "good", text: `Fiscal & Banking Solvency preserved: End Debt/GDP ${s.debtToGdp.toFixed(0)}% (Peak ${m.maxDebtToGdp.toFixed(0)}%), Min Bank CET1 ${m.minCet1.toFixed(1)}% (zero bailout), 97% Living Std ${s.rcls97.toFixed(1)}.` });
      }

      if (s.legitimacy >= 82) {
        notes.push({ level: "good", text: `High Sovereign Legitimacy (${s.legitimacy.toFixed(1)}/100): Proof-of-Humanity & Constitutional Assembly enabled ${s.voluntaryAuthPct.toFixed(1)}% Voluntary Authenticity, Gini ${s.gini.toFixed(3)}, and Unpaid Care Index ${s.unpaidCareIdx.toFixed(0)}.` });
      } else {
        notes.push({ level: s.legitimacy < 50 ? "bad" : "warn", text: `Legitimacy Deficit (${s.legitimacy.toFixed(1)}/100, DemLev ${s.demLeverage.toFixed(0)}, Gini ${s.gini.toFixed(3)}): strengthen Inalienable Citizen SWF, Proof-of-Humanity, and Constitutional Assembly brakes.` });
      }

      return {
        total, grade, verdictTitle, notes,
        layers: [
          { name: "1. Physical Uptime & MRO", score: Math.round(l1), detail: `Avg Tile ${(avgTileOut * 100).toFixed(0)}% · Min GDP ${m.minGrossGdp.toFixed(0)}` },
          { name: "2. Capital Efficiency & Net GDP", score: Math.round(l2), detail: `Net GDP ${s.netGdpRel.toFixed(0)}% · CapEx ${s.capexShare.toFixed(1)}%` },
          { name: "3. Macro-Fiscal & Bank CET1", score: Math.round(l3), detail: `RCLS ${s.rcls97.toFixed(0)} · Min CET1 ${m.minCet1.toFixed(1)}% · Peak Debt ${m.maxDebtToGdp.toFixed(0)}%` },
          { name: "4. Supply-Chain & Trade Protocol", score: Math.round(l4), detail: `Min Reserve ${minStock.toFixed(1)}m · ${c.protocol === "ai_clearinghouse_mwh_flop" ? "ATP (97% VAT)" : "Legacy FX/Barter"}` },
          { name: "5. Authenticity & Legitimacy", score: Math.round(l5), detail: `Legit ${s.legitimacy.toFixed(0)} · Auth ${s.voluntaryAuthPct.toFixed(1)}% · Gini ${s.gini.toFixed(3)}` },
        ]
      };
    }
  }

  return { TILE_DEFS, EXTERNAL_REGIONS, PRESETS, Simulation };
})();

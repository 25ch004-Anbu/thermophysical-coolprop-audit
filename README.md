# `L-01` — Reproducible Thermophysical Property & Steam-Table Surrogate Verification Suite (`CoolProp` Baseline)

![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue.svg)
![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)
![Version](https://img.shields.io/badge/version-1.0.0-teal.svg)
![Cost](https://img.shields.io/badge/execution-₹0_open_source-brightgreen.svg)

> **Domain:** ChemE Data Science & AI | **Tier:** Foundational | **Priority Score:** 8.24/10 (Rank #27)  
> **Contribution Class:** `Integration + Verification Oracle` | **Data Provenance:** `coolprop_reference_eos`

## Engineering Problem
Embedded microcontrollers, fast Monte Carlo optimizers, and textbook calculators often replace slow EOS calls with ad-hoc polynomial curve fits (`Cp(T)`, `P_sat(T)`, `h_fg`) without verifying error spikes near the **critical point** or extrapolation boundaries!

## Scope & Implementation Summary
CoolProp-backed thermophysical property oracle auditing empirical steam/latent-heat surrogates and quantifying the -37.3% water / -34.9% ethanol hardcoded ΔH_vap error in E:/chem os.

## Mathematical Model & Governing Equations
- Latent heat of vaporization: $\Delta H_{vap}(P) = h_g(P, Q=1) - h_l(P, Q=0)$ (via CoolProp HEOS)
- Relative surrogate error: $\varepsilon(\%) = 100 \frac{\Delta H_{surrogate} - \Delta H_{CoolProp}}{\Delta H_{CoolProp}}$

## Verification Plot
![Verification Plot](results/overview.png)



## Quickstart (₹0 Local Reproduction)
```bash
git clone https://github.com/25ch004-Anbu/thermophysical-coolprop-audit.git
cd thermophysical-coolprop-audit
python -m pip install -e ".[dev]"
ruff check src tests
pytest -v
python -m thermo_audit.cli --out-dir results
```

## Repository Layout
```text
thermophysical-coolprop-audit/
├── src/thermo_audit/          # Pure typed engineering model & CLI
├── tests/                   # Unit tests, conservation & benchmark checks
├── docs/LIMITATIONS.md      # Honest scope, bounds & upgrade path
├── results/                 # Reproducible summary JSON, report & PNG figure
├── .github/workflows/ci.yml # Automated ruff + pytest CI
├── CITATION.cff
├── LICENSE
└── pyproject.toml
```

## Known Limitations & Honest Scope
See [docs/LIMITATIONS.md](docs/LIMITATIONS.md). All computational results are strictly separated from unperformed physical lab measurements; zero experimental/CFD/GPU data is fabricated.

## References
- Bell, I. H., Wronski, J., Quoilin, S., & Lemort, V. (2014). *Ind. Eng. Chem. Res.*, 53(6), 2498-2508 (CoolProp).

## Citation
Cite using [`CITATION.cff`](CITATION.cff) — `https://github.com/25ch004-Anbu/thermophysical-coolprop-audit`.

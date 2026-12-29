"""CoolProp saturation property queries and surrogate error audit."""

from __future__ import annotations

import CoolProp.CoolProp as CP
import numpy as np


def latent_heat_kj_kmol(fluid: str, pressure_pa: float = 101_325.0) -> dict[str, float]:
    """Return CoolProp molar latent heat of vaporization (kJ/kmol) and T_sat (K)."""
    t_sat = float(CP.PropsSI("T", "P", pressure_pa, "Q", 0, fluid))
    h_l = float(CP.PropsSI("HMOLAR", "P", pressure_pa, "Q", 0, fluid))
    h_v = float(CP.PropsSI("HMOLAR", "P", pressure_pa, "Q", 1, fluid))
    return {"fluid": fluid, "P_Pa": pressure_pa, "T_sat_K": t_sat, "dH_vap_kJ_kmol": h_v - h_l}  # CoolProp HMOLAR is J/mol == kJ/kmol


def audit_legacy_surrogate(hardcoded_kj_kmol: float = 25_500.0, pressures_bar: list[float] | None = None) -> dict[str, object]:
    """Compare hardcoded E:/chem os latent heat (25,500 kJ/kmol) against CoolProp Water & Ethanol."""
    p_bars = pressures_bar or [0.5, 1.01325, 2.0, 5.0, 10.0]
    records = []
    for fluid in ("Water", "Ethanol"):
        for pb in p_bars:
            ref = latent_heat_kj_kmol(fluid, pb * 1e5)
            err_pct = 100.0 * (hardcoded_kj_kmol - ref["dH_vap_kJ_kmol"]) / ref["dH_vap_kJ_kmol"]
            records.append({
                "fluid": fluid,
                "P_bar": pb,
                "T_sat_C": ref["T_sat_K"] - 273.15,
                "dH_CoolProp_kJ_kmol": ref["dH_vap_kJ_kmol"],
                "dH_legacy_kJ_kmol": hardcoded_kj_kmol,
                "error_pct": float(err_pct),
            })
    # Also verify Antoine-free Clausius-Clapeyron steam curve density
    ps = np.linspace(1e5, 20e5, 15)
    ts = [float(CP.PropsSI("T", "P", float(p), "Q", 0, "Water")) - 273.15 for p in ps]
    return {"records": records, "steam_curve_P_bar": [float(p / 1e5) for p in ps], "steam_curve_T_C": ts}

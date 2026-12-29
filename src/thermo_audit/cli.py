"""CLI generating CoolProp vs legacy surrogate audit plot and summary."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from thermo_audit.audit import audit_legacy_surrogate


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out-dir", default="results")
    args = parser.parse_args()
    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    res = audit_legacy_surrogate()
    recs = res["records"]
    wat = [r for r in recs if r["fluid"] == "Water"]
    eth = [r for r in recs if r["fluid"] == "Ethanol"]

    fig, axes = plt.subplots(1, 2, figsize=(11.5, 4.4), dpi=180)
    axes[0].plot([r["P_bar"] for r in wat], [r["dH_CoolProp_kJ_kmol"] for r in wat], "o-", label="CoolProp Water")
    axes[0].plot([r["P_bar"] for r in eth], [r["dH_CoolProp_kJ_kmol"] for r in eth], "s-", label="CoolProp Ethanol")
    axes[0].axhline(25500, color="#dc2626", ls="--", lw=1.8, label="Legacy E:/chem os (25,500)")
    axes[0].set(xlabel="Pressure (bar)", ylabel=r"$\Delta H_{vap}$ (kJ/kmol)", title="Latent Heat Oracle vs Legacy Constant")
    axes[0].legend(fontsize=8)
    axes[0].grid(alpha=0.25)

    axes[1].plot(res["steam_curve_P_bar"], res["steam_curve_T_C"], color="#0f766e", lw=2)
    axes[1].set(xlabel="Pressure (bar)", ylabel="$T_{sat}$ (°C)", title="CoolProp Saturated Steam Curve")
    axes[1].grid(alpha=0.25)

    fig.tight_layout()
    fig.savefig(out_dir / "overview.png", dpi=180, bbox_inches="tight")
    plt.close(fig)

    w1 = next(r for r in wat if abs(r["P_bar"] - 1.01325) < 1e-3)
    e1 = next(r for r in eth if abs(r["P_bar"] - 1.01325) < 1e-3)
    summary = {"project_id": "L-01", "data_origin": "coolprop_reference_eos", "water_1atm": w1, "ethanol_1atm": e1, "records": recs}
    (out_dir / "summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    (out_dir / "VERIFICATION_REPORT.md").write_text(
        f"# L-01 Verification Report\n\n"
        f"- **Water @ 1 atm:** CoolProp = {w1['dH_CoolProp_kJ_kmol']:.1f} kJ/kmol vs legacy 25,500 (**{w1['error_pct']:.2f}%** error)\n"
        f"- **Ethanol @ 1 atm:** CoolProp = {e1['dH_CoolProp_kJ_kmol']:.1f} kJ/kmol vs legacy 25,500 (**{e1['error_pct']:.2f}%** error)\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()

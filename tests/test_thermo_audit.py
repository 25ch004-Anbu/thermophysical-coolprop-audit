import pytest

from thermo_audit.audit import audit_legacy_surrogate, latent_heat_kj_kmol


def test_water_1atm_boiling_and_latent_heat():
    r = latent_heat_kj_kmol("Water", 101_325.0)
    assert r["T_sat_K"] == pytest.approx(373.124, abs=0.1)
    assert r["dH_vap_kJ_kmol"] == pytest.approx(40_650.0, abs=100.0)


def test_legacy_error_detected():
    res = audit_legacy_surrogate(25_500.0, [1.01325])
    errs = {r["fluid"]: r["error_pct"] for r in res["records"]}
    assert errs["Water"] < -35.0
    assert errs["Ethanol"] < -30.0

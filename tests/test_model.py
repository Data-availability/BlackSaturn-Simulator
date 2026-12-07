"""Basic unit tests for BlackSaturn package."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
import numpy as np
from blacksaturn import SaturnModel
from blacksaturn.metric import SaturnMetric
from blacksaturn.geodesics import EffectivePotential

def test_horizon_ordering():
    m = SaturnMetric(M=1.0, q=2.0)
    assert m.r_s < m.r_r, "Soliton must lie inside ring horizon"

def test_dilaton_monotone():
    m = SaturnMetric(M=1.0, q=2.0, qmag=0.6)
    r = np.linspace(m.r_s*1.01, m.r_r*0.99, 100)
    phi = m.dilaton(r)
    assert np.all(np.diff(phi) > 0), "Dilaton must increase toward r_r"

def test_B_field_enhancement():
    m = SaturnMetric(M=1.0, q=2.0, qmag=0.6)
    ratio = m.B_field_norm(m.r_s)
    assert ratio > 1.0, "B must be stronger at soliton than at ring horizon"

def test_redshift_ratio_range():
    for q in [1.0, 2.0, 5.0]:
        for pf in [0.05, 0.10, 0.20]:
            model = SaturnModel(q=q, psi_frac=pf)
            rat = model.redshift_ratio()
            assert 0.5 < rat < 1.5, f"ratio={rat:.3f} out of physical range (q={q})"

def test_kk_barrier_position():
    m = SaturnMetric(M=1.0, q=2.0, psi_frac=0.10)
    veff = EffectivePotential(m)
    r2 = veff.kk_barrier_peak(None)
    assert r2 > m.r_r, "KK barrier must lie outside ring horizon"

def test_falsifiability_window():
    """Core prediction: ratio in [0.70, 0.90] for q in [1,5], eta=0.10."""
    hits = 0
    for q in np.linspace(1.0, 5.0, 20):
        model = SaturnModel(q=float(q), psi_frac=0.10)
        rat = model.redshift_ratio()
        if 0.70 <= rat <= 0.90:
            hits += 1
    assert hits >= 12, f"Only {hits}/20 parameter points fall in falsifiability window"

if __name__ == '__main__':
    for name, fn in list(globals().items()):
        if name.startswith('test_'):
            fn()
            print(f"  ✓ {name}")
    print("All tests passed.")

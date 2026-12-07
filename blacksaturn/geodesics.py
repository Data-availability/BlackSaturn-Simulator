"""
Effective potential for equatorial null rays (single & double barrier).
"""
import numpy as np

class EffectivePotential:
    def __init__(self, metric, E=1.0, L=0.0):
        self.m = metric
        self.E = E
        self.L = L

    def V_kerr(self, r):
        """Standard Kerr photon-sphere barrier."""
        m = self.m
        D = m.Delta(r)
        return (D / r**2) * ((m.a * self.E - self.L)**2 / r**2)

    def V_kk(self, r):
        """Additional KK magnetic barrier at r2_max."""
        m = self.m
        sigma = m.Rpsi
        r2max = m.r_r + sigma**2 / (2*(m.r_r - m.r_s))
        height = 0.30 * np.exp(-((r - r2max)/sigma)**2 * 0.5)
        return height

    def V_total(self, r):
        return self.V_kerr(r) + self.V_kk(r)

    def photon_sphere(self, r_grid):
        """Find r1_max numerically."""
        V = self.V_kerr(r_grid)
        idx = np.argmax(V)
        return r_grid[idx]

    def kk_barrier_peak(self, r_grid):
        """Find r2_max numerically."""
        m = self.m
        return m.r_r + m.Rpsi**2 / (2*(m.r_r - m.r_s))

    def redshift_ratio(self):
        """Analytic two-stage redshift ratio eq.(31)."""
        m = self.m
        q = m.q
        return np.sqrt(1 + 1/q) * np.exp(-np.pi * m.Rpsi / m._dr)

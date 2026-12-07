"""
Dilaton ODE solver (numerical check against analytic solution).
"""
import numpy as np
from scipy.integrate import solve_ivp

class DilatonMaxwellSolver:
    def __init__(self, metric):
        self.m = metric

    def _rhs(self, r, y):
        m = self.m
        D = m.Delta(r)
        mu = 2*(r - m.M)/D - 2.0/r
        S = (np.sqrt(6)/2) * m.dil0 * m.qmag**2 / r**2
        phi, dphi = y
        return [dphi, S - mu*dphi]

    def solve(self, r_grid):
        m = self.m
        r0 = m.r_s * 1.001
        y0 = [0.0, 0.0]
        sol = solve_ivp(self._rhs, [r0, m.r_r*0.999], y0,
                        t_eval=r_grid[(r_grid > r0) & (r_grid < m.r_r*0.999)],
                        rtol=1e-9, atol=1e-12, method='DOP853')
        return sol.t, sol.y[0]

    def analytic(self, r):
        m = self.m
        coeff = (np.sqrt(6)/6) * m.dil0 * m.qmag**2 / m.M
        return -coeff / r   # phi(r) - phi0

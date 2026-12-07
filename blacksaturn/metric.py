"""
Equatorial-plane effective 4D Kerr-KK metric extracted from the
doubly-spinning black-saturn KK reduction.
"""
import numpy as np

class SaturnMetric:
    def __init__(self, M=1.0, q=2.0, a_frac=0.95, qmag=0.6, psi_frac=0.10):
        self.M = M
        self.q = q
        self.a = a_frac * M
        self.qmag = qmag * M
        self.r_s = M / (1 + q)        # soliton horizon (approximate)
        self.r_r = q * M / (1 + q)    # ring horizon (approximate)
        self._dr = max(self.r_r - self.r_s, 1e-10)
        self.Rpsi = psi_frac * self._dr
        self.dil0 = 1.0               # e^{sqrt6 phi_0}

    def Delta(self, r):
        return r**2 - 2*self.M*r + self.a**2 + self.qmag**2

    def dilaton(self, r):
        """Analytic dilaton profile eq.(28) of companion paper."""
        coeff = (np.sqrt(6)/6) * self.dil0 * self.qmag**2 / self.M
        return 1.0 - coeff / r   # normalised phi/phi0

    def B_field(self, r):
        """Magnetic field profile including dilaton back-reaction eq.(29)."""
        exponent = self.dil0 * self.qmag**2 * (self.r_r - self.r_s) \
                   / (self.M * self.r_s * self.r_r)
        return (self.qmag / r**2) * np.exp(self.dil0 * self.qmag**2 / (self.M * r))

    def B_field_norm(self, r):
        return self.B_field(r) / self.B_field(self.r_r)

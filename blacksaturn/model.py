"""
High-level SaturnModel API.
"""
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from .metric import SaturnMetric
from .fields import DilatonMaxwellSolver
from .geodesics import EffectivePotential

class SaturnModel:
    def __init__(self, M=1.0, q=2.0, a_frac=0.95, qmag=0.6, psi_frac=0.10):
        self.metric = SaturnMetric(M, q, a_frac, qmag, psi_frac)
        self.solver = DilatonMaxwellSolver(self.metric)
        self.veff = EffectivePotential(self.metric)
        self.r_grid = np.linspace(self.metric.r_s*1.005,
                                   self.metric.r_r*0.995, 800)

    def solve(self):
        pass  # analytic solutions only in this release

    def redshift_ratio(self):
        return self.veff.redshift_ratio()

    def print_summary(self):
        m = self.metric
        rr = self.redshift_ratio()
        B_ratio = m.B_field_norm(m.r_s)
        print(f"r_s = {m.r_s:.4f} M, r_r = {m.r_r:.4f} M")
        print(f"R_psi = {m.Rpsi:.4f} M")
        print(f"Redshift ratio zeta_in/zeta_out = {rr:.4f}")
        print(f"E_in/E_out at q_iron = {1/rr:.4f}")
        print(f"B(r_s)/B(r_r) = {B_ratio:.3f}")

    def plot_veff(self, outpath="output/veff.pdf"):
        m = self.metric
        r = np.linspace(m.r_s*1.01, m.r_r*2.5, 1200)
        fig, ax = plt.subplots(figsize=(6,3.8))
        ax.plot(r/m.M, self.veff.V_kerr(r), 'k--', lw=1.4, label='Kerr only')
        ax.plot(r/m.M, self.veff.V_total(r), 'b-', lw=2.0, label='KK saturn')
        ax.axvline(m.r_s/m.M, color='r', ls=':', lw=1.2, label=r'$r_s$')
        ax.axvline(m.r_r/m.M, color='orange', ls=':', lw=1.2, label=r'$r_r$')
        ax.set_xlabel(r'$r/M$', fontsize=12)
        ax.set_ylabel(r'$V_{\rm eff}(r)$', fontsize=12)
        ax.legend(fontsize=9)
        ax.set_ylim(-0.02, None)
        plt.tight_layout()
        plt.savefig(outpath, dpi=200)
        plt.close()

    def plot_profiles(self, outpath="output/dilaton_B.pdf"):
        m = self.metric
        r = self.r_grid
        fig, ax = plt.subplots(figsize=(6,3.8))
        ax.plot(r/m.M, m.dilaton(r), 'b-', lw=2.0, label=r'$\varphi(r)/\varphi_0$')
        ax.plot(r/m.M, m.B_field_norm(r), 'r--', lw=2.0, label=r'$B(r)/B(r_r)$')
        ax.axvline(m.r_s/m.M, color='r', ls=':', lw=1.2)
        ax.axvline(m.r_r/m.M, color='orange', ls=':', lw=1.2)
        ax.set_xlabel(r'$r/M$', fontsize=12)
        ax.legend(fontsize=9)
        plt.tight_layout()
        plt.savefig(outpath, dpi=200)
        plt.close()

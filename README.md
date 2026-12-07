# BlackSaturn-Simulator

**Interactive numerical simulator for five-dimensional Kaluza–Klein black saturns**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0000--9429--262X-green)](https://orcid.org/0009-0000-9429-262X)
<a href="https://data-availability.github.io/BlackSaturn-Simulator/web" target="_blank">
  <img src="https://shields.io/badge/Live Simulator-blue" alt="Live Simulator">
</a>


---

## Overview

This repository accompanies the paper series:

> **[1] Black Saturn in Five Dimensions: Pinning Resolution of the 
>Double-Extremal Equilibrium Obstruction**  
> Ahmed A. Elmotamed — *Journal of High Energy Physics*, preprint 2026

> **[2] Observational Signatures of Black Saturn: 
>Two-Stage Gravitational Redshift, Quasi-Periodic Outbursts**  
> Ahmed A. Elmotamed — *in preparation*

> **[3] Five-Dimensional Hyperspace as a Dynamically Magnetised
>Medium: for Compound Ring-Soliton Black Holes
> and Their High-Energy Astrophysical Consequences**  
> Ahmed A. Elmotamed — *in preparation*

The simulator computes and visualises: effective null-geodesic potentials,
dilaton and magnetic-field radial profiles, iron K$\alpha$ secondary-peak
predictions, and the KK fibre bundle topology — all from the analytic
framework of papers [1]–[3]. 

---

## Physical model

The five-dimensional doubly-spinning black-saturn metric (Armas 2026,
arXiv:2611.20701) is reduced to a four-dimensional Brans–Dicke–Maxwell
system along the ring's compact $S^1$ direction $\Phi$:

$$
S_{(4)} = \frac{1}{16\pi G_4}\int d^4x\,\sqrt{-g}\left[
  R_{(4)} - \tfrac{1}{2}(\partial\varphi)^2
  - \tfrac{1}{4}e^{\sqrt{6}\,\varphi}F_{ab}F^{ab}
\right]
$$

The coupling $e^{\sqrt{6}\,\varphi}$ is fixed uniquely by five-dimensional
vacuum gravity; no free parameters are introduced.

The analytic dilaton profile in the inter-horizon region $\mathcal{G}_{\mathrm{sub}}=[r_s,r_r]$ is

$$
\varphi(r) = \varphi_0
  - \frac{\sqrt{6}}{6}\cdot\frac{e^{\sqrt{6}\varphi_0}\,q_{\mathrm{mag}}^2}{Mr}
  + \mathcal{O}\!\left(\!\left(\frac{q_{\mathrm{mag}}^2}{Mr}\right)^{\!2}\right)
$$

and the falsifiable two-stage redshift ratio is

$$
\boxed{
\frac{\zeta_{\mathrm{in}}}{\zeta_{\mathrm{out}}}
= \sqrt{1+\tfrac{1}{q}}\;\exp\!\left(-\frac{\pi R_\psi}{r_r - r_s}\right)
\in [0.70,\,0.90]
\quad\text{for }q\in[1,5],\;M\in[50,100]\,M_\odot
}
$$

---

## Browser simulator (no installation required)

Open the files in `web/` directly in any modern browser:

| Page | File | Description |
|------|------|-------------|
| Home | `web/index.html` | Overview and navigation |
| Effective potential | `web/veff.html` | Double-barrier $V_{\rm eff}(r)$ with live sliders |
| Dilaton & B profiles | `web/profiles.html` | $\varphi(r)/\varphi_0$ and $B(r)/B(r_r)$ in $\mathcal{G}_{\rm sub}$ |
| Iron K$\alpha$ spectra | `web/spectra.html` | Secondary peak, ratio table, falsifiability window |
| Topology | `web/topology.html` | Rod diagram, KK bundle animation, defect vector field |

All pages are self-contained HTML/CSS/JS with zero dependencies.

---

## Python package

### Requirements

```
numpy>=1.24
scipy>=1.10
matplotlib>=3.7
pyyaml>=6.0
```

### Installation

```bash
git clone https://github.com/Data-availability/BlackSaturn-Simulator.git
cd BlackSaturn-Simulator
pip install -r requirements.txt
```

### Command-line usage

```bash
python simulate.py --q 2.0 --qmag 0.6 --a-over-M 0.95 --psi-frac 0.10 --fig all
```

Figures are written to `output/`.

### Python API

```python
from blacksaturn import SaturnModel

model = SaturnModel(q=2.0, qmag=0.6, a_frac=0.95, psi_frac=0.10)
model.solve()
model.print_summary()
model.plot_veff("output/veff.pdf")
model.plot_profiles("output/dilaton_B.pdf")
print("ζ_in/ζ_out =", model.redshift_ratio())
```

---

## Reproducing the paper figures

| Figure | Command |
|--------|---------|
| Fig. 1 — rod diagram | open `web/topology.html` |
| Fig. 2 — dilaton profile | `python simulate.py --fig profiles` |
| Fig. 3 — effective potential (double barrier) | `python simulate.py --fig veff` |
| Table 1 — redshift ratio grid | open `web/spectra.html` |

Default parameters: $q=2$, $q_{\rm mag}=0.6M$, $a/M=0.95$,
$R_\psi=0.10\,(r_r-r_s)$.

---

## Repository structure

```
BlackSaturn-Simulator/
├── blacksaturn/
│   ├── __init__.py
│   ├── metric.py          # Kerr-KK effective 4D metric, dilaton, B-field
│   ├── fields.py          # dilaton ODE solver (analytic + numerical check)
│   ├── geodesics.py       # effective potential, photon sphere, KK barrier
│   └── model.py           # high-level SaturnModel API
├── web/
│   ├── index.html         # home page
│   ├── veff.html          # effective-potential simulator
│   ├── profiles.html      # dilaton and B-field profiles
│   ├── spectra.html       # iron K-α secondary peak
│   └── topology.html      # rod diagram and KK bundle topology
├── configs/
│   └── default.yaml
├── output/                # generated figures (git-ignored)
├── simulate.py            # command-line driver
├── requirements.txt
├── LICENSE
└── README.md
```

---

## Citation

If you use this code, please cite the companion papers:

```bibtex
@article{Elmotamed:2026bs1,
  author  = {Elmotamed, Ahmed A.},
  title   = {Horizon Screening and Extremal Equilibrium
             in Five-Dimensional Black Saturns},
  journal = {JHEP},
  year    = {2026},
  note    = {preprint}
}

@article{Elmotamed:2027bs2,
  author  = {Elmotamed, Ahmed A.},
  title   = {Observational Signatures of Black Saturn: Two-Stage
             Gravitational Redshift, Quasi-Periodic Outbursts},
  journal = {in preparation},
  year    = {2027}
}

@article{Elmotamed:2027bs3,
  author  = {Elmotamed, Ahmed A.},
  title   = {Five-Dimensional Hyperspace as a Dynamically Magnetised
            Medium: for Compound Ring-Soliton Black Holes},
  journal = {in preparation},
  year    = {2027}
}
```

The doubly-spinning black-saturn exact solution used as the starting point is:

```bibtex
@article{Armas:2026xx,
  author  = {Armas, Jay},
  title   = {Doubly-spinning Black Saturns},
  year    = {2026},
  eprint  = {2611.20701},
  archivePrefix = {arXiv},
  primaryClass  = {hep-th}
}
```

---

## Data availability

No observational data are used.  All numerical estimates are derived from
the published exact solution (Armas 2026) combined with the analytic
framework of papers [1]–[3].  This repository provides the illustrative
simulation code used to generate the figures.

---

## License

MIT License — see [LICENSE](LICENSE).

---

## Contact

**Ahmed A. Elmotamed**  
Physics Department, Faculty of Science, Cairo University, Cairo 11566, Egypt  
Department of Natural and Mathematical Sciences, State University of Novi Pazar, 36300 Serbia  
abdelmotamed@iunp.edu.rs  
ORCID: [0009-0000-9429-262X](https://orcid.org/0009-0000-9429-262X)

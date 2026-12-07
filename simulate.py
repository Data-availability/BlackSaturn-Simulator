#!/usr/bin/env python3
"""
simulate.py – command-line driver for BlackSaturn-Simulator.
Usage: python simulate.py [--fig veff|profiles|spectra|all] [options]
"""
import argparse, os, numpy as np
os.makedirs("output", exist_ok=True)

def main():
    parser = argparse.ArgumentParser(description="BlackSaturn Simulator")
    parser.add_argument("--q",        type=float, default=2.0)
    parser.add_argument("--qmag",     type=float, default=0.6)
    parser.add_argument("--a-over-M", type=float, default=0.95)
    parser.add_argument("--psi-frac", type=float, default=0.10)
    parser.add_argument("--fig",      default="all",
                        choices=["veff","profiles","spectra","all"])
    parser.add_argument("--outdir",   default="output")
    args = parser.parse_args()

    from blacksaturn import SaturnModel
    model = SaturnModel(q=args.q, a_frac=args.a_over_M,
                        qmag=args.qmag, psi_frac=args.psi_frac)
    model.solve()
    model.print_summary()

    if args.fig in ("veff","all"):
        model.plot_veff(f"{args.outdir}/veff.pdf")
        print(f"  → {args.outdir}/veff.pdf")
    if args.fig in ("profiles","all"):
        model.plot_profiles(f"{args.outdir}/dilaton_B.pdf")
        print(f"  → {args.outdir}/dilaton_B.pdf")

if __name__ == "__main__":
    main()

"""Step 5: compare the solar-age model against BS05(OP) and the nominal Sun.

Differences are (model - reference) / reference, as percentages.

Usage:
    python analysis/validate_solar.py [PROFILE]
"""

import csv
import sys
from pathlib import Path

import mesa_reader as mr
import numpy as np

REPO = Path(__file__).resolve().parent.parent
DEFAULT_PROFILE = REPO / "inlists/1.0M_solar/profile_solar_age.data"
BS05 = REPO / "data/bs05op_table1.csv"

# IAU 2015 Resolution B3 nominal values. The model is in solar units, so L and R targets are 1.
NOMINAL = {"L": 1.0, "R": 1.0, "Teff": 5772.0}


def read_bs05():
    with open(BS05) as f:
        rows = csv.DictReader(line for line in f if not line.startswith("#"))
        return {row["quantity"]: float(row["value"]) for row in rows}


def model_values(path):
    p = mr.MesaData(str(path))
    # index 0 is the surface, -1 is the centre
    conv = p.gradr > p.grada
    k_top = np.argmax(conv)  # outermost convective zone, below the radiative photosphere
    k_base = k_top + np.argmax(~conv[k_top:])  # first radiative zone beneath the envelope
    return p, {
        "L": p.photosphere_L,
        "R": p.photosphere_r,
        "Teff": p.Teff,
        "Rcz": p.radius[k_base],
        "Y_surf": p.y_mass_fraction_He[0],
        "Z_surf": p.z_mass_fraction_metals[0],
        "Y_c": p.y_mass_fraction_He[-1],
        "Z_c": p.z_mass_fraction_metals[-1],
        "T_c": 10 ** p.logT[-1],
        "rho_c": 10 ** p.logRho[-1],
    }


def main():
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_PROFILE
    p, m = model_values(path)
    bs05 = read_bs05()

    print(f"profile: {path}")
    print(f"age:     {p.star_age:.4e} yr\n")
    print(f"{'quantity':<8} {'model':>12} {'reference':>12} {'diff':>8}  source")
    for key, ref, src in [
        ("L", NOMINAL["L"], "nominal Sun"),
        ("R", NOMINAL["R"], "nominal Sun"),
        ("Teff", NOMINAL["Teff"], "nominal Sun"),
        ("Rcz", bs05["Rcz"], "BS05(OP)"),
        ("Y_surf", bs05["Y_surf"], "BS05(OP)"),
        ("Z_surf", bs05["Z_surf"], "BS05(OP)"),
        ("Y_c", bs05["Y_c"], "BS05(OP)"),
        ("Z_c", bs05["Z_c"], "BS05(OP)"),
    ]:
        diff = 100 * (m[key] - ref) / ref
        print(f"{key:<8} {m[key]:>12.5g} {ref:>12.5g} {diff:>+7.2f}%  {src}")

    # BS05 Table 1 does not list these; reference values still to be sourced
    print(f"{'T_c':<8} {m['T_c']:>12.5g} {'--':>12} {'--':>8}  not yet sourced")
    print(f"{'rho_c':<8} {m['rho_c']:>12.5g} {'--':>12} {'--':>8}  not yet sourced")


if __name__ == "__main__":
    main()

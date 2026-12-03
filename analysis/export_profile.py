"""Export one MESA profile as a small JSON file for the 3D cutaway pages.

MESA profiles have ~1,500 zones and ~150 columns. The web pages only need a
few quantities, so this script resamples them onto an evenly spaced radial
grid (centre to surface) and writes compact JSON. Whole-star numbers (total
fusion power, pp/CNO split, convection zones, ...) are computed here from the
full-resolution profile, not from the resampled grid.

Usage (from the repo root, venv active):

    python analysis/export_profile.py inlists/0.30M/profile_end.data --out data/web/mdwarf_0.30M.json
"""

import argparse
import json
from pathlib import Path

import mesa_reader as mr
import numpy as np

MSUN_G = 1.98847e33     # g
LSUN = 3.828e33         # erg/s, IAU 2015 nominal
RSUN_KM = 695700.0      # km, IAU 2015 nominal
LOGG_SUN = 4.438        # log10 of solar surface gravity in cm/s^2


def convection_zones(r, conv, min_frac=0.002):
    """Split the star into convective/radiative layers, centre outward.

    Layers thinner than min_frac of the radius are merged into their
    neighbours so one-zone flickers do not show up as boundaries.
    Returns [[r_inner, r_outer, "convective" | "radiative"], ...] in Rsun.
    """
    R = r[-1]
    zones = []
    start = 0
    for k in range(1, len(r) + 1):
        if k == len(r) or conv[k] != conv[start]:
            zones.append([float(r[start - 1]) if start else 0.0, float(r[k - 1]), bool(conv[start])])
            start = k
    merged = []
    for z in zones:
        if merged and (z[1] - z[0] < min_frac * R or z[2] == merged[-1][2]):
            merged[-1][1] = z[1]
        else:
            merged.append(z)
    return [[round(a, 5), round(b, 5), "convective" if c else "radiative"] for a, b, c in merged]


def export(path, n_points=400):
    p = mr.MesaData(str(path))

    # MESA stores zones surface-first; reverse so index 0 is the centre.
    rev = lambda a: np.asarray(a)[::-1]
    r = rev(p.radius)                          # Rsun, outer edge of each zone
    T = 10 ** rev(p.logT)                      # K
    rho = 10 ** rev(p.logRho)                  # g/cm^3
    P = 10 ** rev(p.logP)                      # dyn/cm^2
    eps = rev(p.eps_nuc)                       # erg/g/s
    q = rho * eps * 0.1                        # W/m^3 (erg/cm^3/s x 0.1)
    X = rev(p.x_mass_fraction_H)
    Y = rev(p.y_mass_fraction_He)
    CO = rev(p.c12) + rev(p.o16)               # carbon + oxygen mass fraction
    eta = rev(p.eta)                           # electron degeneracy parameter
    kap = 10 ** rev(p.log_opacity)             # cm^2/g
    Lr = rev(p.luminosity)                     # Lsun flowing out through each radius
    conv = rev(p.gradr > p.grada)              # True where radiation can't carry the energy
    dm = np.diff(rev(p.mass) * MSUN_G, prepend=0.0)

    # whole-star numbers from the full profile
    R, M, L = float(r[-1]), float(p.star_mass), float(p.photosphere_L)
    Lnuc_cum = np.cumsum(eps * dm)
    Lnuc = float(Lnuc_cum[-1])
    Lpp, Lcno = float(np.sum(rev(p.pp) * dm)), float(np.sum(rev(p.cno) * dm))
    fusing = Lnuc > 1e-3 * L * LSUN  # fusion is at least 0.1% of the light
    if fusing:
        frac = Lnuc_cum / Lnuc
        r50, r90 = (float(np.interp(f, frac, r)) for f in (0.5, 0.9))
        r_peak = float(r[np.argmax(4 * np.pi * (r * 6.957e10) ** 2 * q)])
    else:
        r50 = r90 = r_peak = None
    mean_rho = M * MSUN_G / (4 / 3 * np.pi * (R * 6.957e10) ** 3)

    grid = np.linspace(0, R, n_points)
    nearest = np.clip(np.searchsorted(r, grid), 0, len(r) - 1)
    sig = lambda a: [float(f"{v:.4g}") for v in a]
    on_grid = lambda a: sig(np.interp(grid, r, a))

    return {
        "r": [round(float(v), 6) for v in grid],
        "T": on_grid(T),
        "rho": on_grid(rho),
        "P": on_grid(P),
        "q": sig(np.clip(np.interp(grid, r, q), 0, None)),
        "Lfrac": sig(np.interp(grid, r, Lr) / L),
        "X": on_grid(np.clip(X, 0, 1)),
        "Y": on_grid(np.clip(Y, 0, 1)),
        "CO": on_grid(np.clip(CO, 0, 1)),
        "eta": on_grid(eta),
        "kap": on_grid(kap),
        "conv": [bool(conv[k]) for k in nearest],
        "meta": {
            "source": str(path),
            "model": int(p.model_number),
            "mass": M,
            "age": float(p.star_age),
            "R": R,
            "R_km": R * RSUN_KM,
            "Teff": float(p.Teff),
            "L": L,
            "logg": LOGG_SUN + np.log10(M) - 2 * np.log10(R),
            "mean_rho": float(mean_rho),
            "Tc": float(T[0]), "rhoc": float(rho[0]), "Pc": float(P[0]), "etac": float(eta[0]),
            "Xc": float(X[0]), "Yc": float(Y[0]), "COc": float(CO[0]),
            "qc": float(q[0]),
            "Xsurf": float(X[-1]), "Ysurf": float(Y[-1]),
            "Lnuc": Lnuc / LSUN,
            "Lnuc_over_L": Lnuc / LSUN / L,
            "pp_share": Lpp / (Lpp + Lcno) if Lpp + Lcno > 0 else None,
            "cno_share": Lcno / (Lpp + Lcno) if Lpp + Lcno > 0 else None,
            "r50": r50, "r90": r90, "r_peak": r_peak,
            "zones": convection_zones(r, conv),
        },
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("profile", type=Path, help="MESA profile .data file")
    ap.add_argument("--out", type=Path, required=True, help="output .json path")
    args = ap.parse_args()

    data = export(args.profile)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(data, separators=(",", ":")))

    m = data["meta"]
    print(f"{args.profile} -> {args.out}")
    print(f"mass {m['mass']:.3f} Msun, age {m['age']/1e9:.3f} Gyr, R {m['R']:.4f} Rsun, L {m['L']:.3e} Lsun, Teff {m['Teff']:.0f} K")
    print(f"Tc {m['Tc']:.4g} K, rho_c {m['rhoc']:.4g} g/cm3, eta_c {m['etac']:.3g}, L_nuc/L {m['Lnuc_over_L']:.3g}")
    print("zones: " + "; ".join(f"{a:.4f}-{b:.4f} {t}" for a, b, t in m["zones"]))


if __name__ == "__main__":
    main()

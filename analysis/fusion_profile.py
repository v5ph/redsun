"""Show where nuclear fusion occurs in one MESA stellar model.

The script reads a single MESA profile, prints diagnostics about its nuclear
energy generation, and saves one PNG plot. The plot shows, on a shared radial axis,
energy generation per unit mass eps(r), volumetric power density q(r) = rho * eps,
the shell contribution dL/dr = 4 pi r^2 q, and the enclosed nuclear luminosity fraction. It does not run MESA or modify the
profile; its only file output is the figure (and its parent directory, if needed).

Run from the repository root with the project's virtual environment activated.
The profile path is a required command-line argument, so the VS Code Run button
without arguments will fail:

    python analysis/fusion_profile.py ~/mesa/runs/1M_pre_ms_to_wd/LOGS_to_end_core_h_burn/profile2.data

Use ``--out`` to choose a different figure path:

    python analysis/fusion_profile.py PROFILE --out figures/my_profile.png
"""

import argparse
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import mesa_reader as mr
import numpy as np

RSUN_CM = 6.957e10  # IAU 2015 nominal solar radius
LSUN_ERG_S = 3.828e33  # IAU 2015 nominal solar luminosity
MSUN_G = 1.98847e33  # Conventional solar mass in grams (nominal GM_sun divided by G)


def load(path):
    """Read one profile and return its data in centre-to-surface order.

    ``p`` is the complete mesa_reader profile object, so other profile columns
    (such as ``p.star_age``) remain available to the caller. The four arrays
    are converted to cgs units: radius ``r`` in cm, density ``rho`` in g/cm^3,
    nuclear energy-generation rate ``eps`` in erg/g/s, and zone mass ``dm`` in
    g. MESA stores zones surface-first, so reversing each column makes index 0
    the central zone and index -1 the outermost zone.
    """
    p = mr.MesaData(str(path))
    r = p.radius[::-1] * RSUN_CM  # Zone outer-edge radii: solar radii -> cm.
    rho = 10 ** p.logRho[::-1]  # Undo log10; density is recorded at zone centres.
    eps = p.eps_nuc[::-1]  # Net nuclear heating after reaction-neutrino losses.
    m = p.mass[::-1] * MSUN_G  # Enclosed mass at each zone's outer edge, in g.
    # Differences between enclosed masses give each shell's mass; the innermost
    # enclosed mass is treated as zero, so prepend=0 gives the central shell too.
    dm = np.diff(m, prepend=0.0)
    return p, r, rho, eps, dm


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("profile", type=Path, help="path to a MESA profile data file")
    ap.add_argument("--out", type=Path, help="figure path (default: figures/fusion_<profile>.png)")
    args = ap.parse_args()

    # Tuple unpacking assigns the five values returned by load() to local names.
    # ``p`` is the profile object; the remaining values are centre-to-surface
    # arrays used for the fusion calculations below.
    p, r, rho, eps, dm = load(args.profile)

    # Volumetric power density: density times specific generation rate, in
    # erg/cm^3/s. This is the local rate per unit volume, highest at the centre.
    q = rho * eps
    # Approximate nuclear luminosity contributed per centimetre of radius by
    # each zone: shell area (4 pi r^2) times volumetric power density.
    # This is the shell-contribution curve, in erg/s/cm.
    dLdr = 4 * np.pi * r**2 * q
    # Sum each zone's specific generation rate times its shell mass from the
    # centre outward. This cumulative nuclear luminosity is in erg/s.
    L_enc = np.cumsum(eps * dm)
    # Normalise by the model's total nuclear luminosity; the final value is 1.
    L_frac = L_enc / L_enc[-1]
    x = r / RSUN_CM  # Convert back to solar radii for the plotted radius axis.

    # The peak of dL/dr locates the shell making the largest contribution per
    # unit radius; interpolation finds radii enclosing specified power fractions.
    k_peak = np.argmax(dLdr)
    r50 = np.interp(0.5, L_frac, x)
    r90 = np.interp(0.9, L_frac, x)
    # Central volumetric power density q. Convert erg/cm^3/s to W/m^3:
    # 1 erg = 1e-7 J and 1 cm^3 = 1e-6 m^3, giving a net factor of 0.1.
    q_centre = 0.1 * q[0]

    # Numeric diagnostics: model mass, age and central hydrogen; total nuclear
    # luminosity and its ratio to the surface luminosity (close to 1 on the main
    # sequence); radius of the shell-contribution peak; 50%/90% power radii; and
    # central power density.
    print(f"profile:            {args.profile}")
    print(f"mass:               {p.star_mass:.3f} Msun")
    print(f"age:                {p.star_age:.4e} yr")
    print(f"central X:          {p.x_mass_fraction_H[-1]:.4f}")
    print(f"L_nuc:              {L_enc[-1] / LSUN_ERG_S:.4e} Lsun")
    print(f"L_nuc / L_surface:  {L_enc[-1] / LSUN_ERG_S / p.photosphere_L:.4f}")
    print(f"dL/dr peak at:      {x[k_peak]:.4f} Rsun")
    print(f"50% of L_nuc within {r50:.4f} Rsun")
    print(f"90% of L_nuc within {r90:.4f} Rsun")
    print(f"central q:          {q_centre:.1f} W/m^3")

    # Crop the plot to 1.5 times the radius containing 99.9% of nuclear power,
    # keeping the low-power outer layers from compressing the central detail.
    rmax = np.interp(0.999, L_frac, x) * 1.5
    fig, ax = plt.subplots(figsize=(7, 4.5))
    # Each rate is divided by its own maximum so all three profiles fit a 0-to-1
    # scale. Their relative absolute magnitudes are therefore not compared here.
    ax.plot(x, eps / eps.max(), label=r"$\varepsilon(r)$ / max  (per mass)")
    ax.plot(x, q / q.max(), label=r"$q(r)=\rho\varepsilon$ / max  (per volume)")
    ax.plot(x, dLdr / dLdr.max(), label=r"$dL/dr$ / max  (per shell)")
    ax.axvline(x[k_peak], color="0.6", lw=0.8, ls=":")
    ax.set_xlim(0, rmax)
    ax.set_ylim(0, 1.05)
    ax.set_xlabel(r"$r$ / $R_\odot$")
    ax.set_ylabel("normalised rate")

    # A twin y-axis lets the cumulative luminosity fraction share the same
    # radial axis as the three independently normalised rate curves.
    ax2 = ax.twinx()
    ax2.plot(x, L_frac, color="k", lw=1, ls="--", label=r"$L(r)/L_{\rm nuc}$")
    ax2.set_ylim(0, 1.05)
    ax2.set_ylabel(r"$L(r)/L_{\rm nuc}$")

    # Combine the line handles from both axes into one legend.
    h1, l1 = ax.get_legend_handles_labels()
    h2, l2 = ax2.get_legend_handles_labels()
    ax.legend(h1 + h2, l1 + l2, loc="center right", frameon=False)
    ax.set_title(f"{p.star_mass:.2f} Msun, age {p.star_age / 1e9:.2f} Gyr")
    fig.tight_layout()

    # Honour --out when supplied; otherwise name the PNG after the input profile.
    out = args.out or Path("figures") / f"fusion_{args.profile.stem}.png"
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out, dpi=150)
    print(f"figure:             {out}")


if __name__ == "__main__":
    main()

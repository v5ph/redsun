# 1.0M_solar_tau100: atmosphere sensitivity run

The solar validation model (`inlists/1.0M_solar`) rerun with **one change**: `atm_table = 'tau_100'` in part 2, the atmosphere tables the 0.30 Msun model needs (see `inlists/0.30M/README.md`, "Attempt 1").

Purpose:
1. Make the Sun–M dwarf comparison differ in mass only.
2. Measure how much the solar model depends on the atmosphere choice.

## Running

Part 1 is not rerun: `prezams.mod` is copied byte-for-byte from `inlists/1.0M_solar` (part 1 sets no atmosphere table, so it would be identical).

```bash
source ~/Documents/GitHub/redsun/redsun-env.sh
cd ~/Documents/GitHub/redsun/inlists/1.0M_solar_tau100
./mk
cp inlist_solar inlist && ./rn1 2>&1 | tee run.log && mv LOGS LOGS_solar
```

Dec 3 2026: 4 min, terminated on `max_age` at 4.61 Gyr.

## Result: the core does not care, the envelope does

From `analysis/validate_solar.py` and `analysis/fusion_profile.py` on both runs. Differences are (model − reference) / reference.

| Quantity | `photosphere` (original) | `tau_100` (this run) | Reference |
|---|---|---|---|
| L | 1.026 (+2.6%) | 1.016 (+1.6%) | 1 (IAU nominal) |
| R | 0.9964 (−0.36%) | 1.037 (**+3.7%**) | 1 (IAU nominal) |
| Teff | 5,820 K (+0.8%) | 5,691 K (−1.4%) | 5,772 K |
| Convection-zone base R_cz | 0.7136 (−0.03%) | 0.7581 (**+6.2%**) | 0.7138 (BS05); 0.713 ± 0.001 (helioseismology) |
| Y_surf | 0.2448 | 0.2422 | 0.243 (BS05) |
| Central T | 1.5785 × 10^7 K | 1.5748 × 10^7 K (−0.2%) | |
| Central ρ | 155.1 g/cm^3 | 154.4 g/cm^3 (−0.4%) | |
| Central q | 269.2 W/m^3 | 265.6 W/m^3 (−1.3%) | |
| Central X | 0.3369 | 0.3393 | |
| dL/dr peak | 0.0926 R☉ | 0.0927 R☉ | |
| 50% / 90% of L_nuc within | 0.106 / 0.182 R☉ | 0.106 / 0.182 R☉ | |

**[Interpretation]**
- **The burning core is insensitive** to the atmosphere choice: central T, ρ, fusion power and the shape of the burning region change by 1.3% or less.
- **The convective envelope is sensitive.** R_cz moves from within 1σ of helioseismology to about 45σ outside it, and the radius grows 3.7%. The outer boundary sets the structure of the convective envelope, together with the mixing length α, which is not calibrated in either run (α = 2.0). A calibrated α would probably absorb much of this, but that is untested.
- So `photosphere` remains the better **validation** model for the Sun, and `tau_100` is the **like-for-like** partner for the M-dwarf comparison. For core quantities, which are what the thesis compares, the two agree to about 1%.

**Why this matters for M dwarfs.** The Sun's radiative core is cut off from the surface, so the surface choice barely reaches it. A fully convective star is mixed from the surface to the centre, so the surface condition is expected to affect the whole star, core included. That is a hypothesis for this project. It is not yet measured: the 0.30 Msun run with `photosphere` tables was numerically unstable, so its numbers cannot serve as a clean comparison.

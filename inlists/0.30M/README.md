# 0.30M: first M-dwarf run

A 0.30 Msun main-sequence model (build order step 6). It is expected to be fully convective, since it is below the ~0.35 Msun transition. Confirm that from the output rather than assuming it.

## Running

```bash
source ~/Documents/GitHub/redsun/redsun-env.sh
cd ~/Documents/GitHub/redsun/inlists/0.30M
./mk
./rn 2>&1 | tee run.log
```

| Output | Contents |
|---|---|
| `LOGS_prezams/` | Part 1: pre-main sequence, 0 to 1 Myr |
| `LOGS_ms/` | Part 2: 1 Myr to 4.61 Gyr |
| `profile_end.data` | Profile at the stopping age. Used for analysis. |

```bash
python analysis/fusion_profile.py inlists/0.30M/profile_end.data --out figures/fusion_0.30M.png
```

## Stopping rule: fixed age of 4.61 Gyr

The spec requires models in a mass sweep to be compared at a comparable evolutionary state, either a fixed central hydrogen fraction or a justified age. This run uses **age**, set to the same 4.61 Gyr as the solar validation model.

**Why not central hydrogen.** A fully convective M dwarf mixes its whole mass through the burning region, so central X falls at the rate of the star's *average* hydrogen consumption. A rough estimate for 0.3 Msun:
- assume L ~ 0.01 Lsun;
- 0.007 of the rest-mass energy is released per unit mass of hydrogen burned;
- so lowering X by 0.1 across the whole star takes of order 10^11 yr, longer than the age of the universe (~1.4 x 10^10 yr).

A rule such as "stop at X_c = 0.60" would therefore model a state no real M dwarf has reached (see the README's main-sequence-only rule). Check this estimate against the run: `fusion_profile.py` prints central X at the end.

**Why 4.61 Gyr.**
- It matches the solar validation model, so the M dwarf and the Sun are compared at the same age with identical physics and composition.
- It is well inside the main-sequence lifetime of every mass in the planned 0.2 to 0.6 Msun sweep.
- **Check:** confirm `L_nuc / L_surface` is close to 1 at the end, meaning the star is on the main sequence and powered by fusion, not still contracting. Lower-mass stars take longer to reach the main sequence.

Record central X at the stopping age for each mass in the sweep, so the evolutionary state is documented alongside the age.

## Differences from inlists/1.0M_solar

Physics, composition (BS05(OP) Y_i = 0.2725, Z_i = 0.0188), opacities, nuclear network, diffusion, atmosphere, mesh and timestep controls are **identical** to the solar run. Only these differ:

| Setting | Solar run | This run | Reason |
|---|---|---|---|
| `initial_mass` | 1.0 | 0.30 | Subject mass |
| `pre_ms_relax_to_start_radiative_core` | `.true.` | `.false.` | The pre-MS relaxation waits for a radiative core to form. A fully convective star may never form one, so the step is skipped. It affects only how the starting model is built, not the main-sequence physics. |
| part 2 inlist / model / profile names | `inlist_solar`, `solar.mod`, `profile_solar_age.data` | `inlist_ms`, `ms.mod`, `profile_end.data` | Generic names for reuse across the mass sweep |
| `atm_table` (part 2) | `'photosphere'` | `'tau_100'` | The `photosphere` tables made this model's surface fail to converge. See "Attempt 1" below. |

## Result (attempt 2, Dec 3 2026)

Part 2 with `tau_100`: 494 models, 1 solver retry, terminated on `max_age` at 4.61 Gyr, 12.5 min. Profile: `profile_end.data`; figure: `figures/fusion_0.30M.png`.

| Quantity | Attempt 2 (final) | Attempt 1 snapshot (3.17 Gyr, unstable surface) |
|---|---|---|
| Radius | 0.302 Rsun | 0.283 Rsun |
| Teff | 3,340 K (steady) | jumping 3,500–4,550 K |
| L_surface | 0.0102 Lsun | unreliable |
| L_nuc / L_surface | 1.002 | 0.89 |
| Central T | 7.44 × 10^6 K | 7.90 × 10^6 K |
| Central density | 90.7 g/cm^3 | 110 g/cm^3 |
| Central q | 11.0 W/m^3 | 35.9 W/m^3 |
| 90% of L_nuc within | 0.115 Rsun (38% of R) | 0.104 Rsun (37% of R) |
| Central X, start → end | 0.7087 → 0.7051 | |
| Energy transport | convective at all 400 grid points | |

Check against published low-mass-star models and observed M-dwarf radii before quoting agreement.

## Attempt 1 (Nov 19 2026): surface instability with `photosphere` tables

The first run used the solar run's `atm_table = 'photosphere'`. Its output is kept in `attempt1/` (the profile is gitignored).

- The solver failed and retried 524 times, almost always with `atm get_table: L < 0`.
- Teff jumped between about 3,500 and 4,550 K from step to step. 2,152 of 3,000 time steps were limited by Teff changes.
- The run hit `max_model_number = 3000` at 3.45 Gyr, short of 4.61 Gyr, and `rn` reported a failure.
- The interior was not affected in the same way: central hydrogen and fusion output changed smoothly.

**Diagnosis (Dec 3 2026).** Three 300-step test runs from the same `prezams.mod` (logs in `tests/`):

| Test | Retries in 300 steps | Teff range | Age reached |
|---|---|---|---|
| `mlt_Pturb_factor = 0` | 47 | 3,497–4,545 K | 0.38 Gyr |
| plus `MLT_option = 'Cox'` | 47 (identical) | 3,497–4,545 K | 0.38 Gyr |
| `atm_table = 'tau_100'` only | **1** | **3,338–3,339 K** | **2.67 Gyr** |

Convection settings made no difference, since over these long time steps TDC reduces to Cox. Changing the atmosphere table fixed it. MESA's documentation describes `tau_100` as "primarily for the evolution of low-mass stars, brown dwarfs, and giant planets". It is built from Castelli & Kurucz (2003) above 3,000 K and the COND models (Allard et al. 2001) below.

**Consequence for the comparison.** The Sun was rerun with `tau_100` in `inlists/1.0M_solar_tau100`, so the two can be compared with mass as the only difference. Its core changed by 1.3% or less, but its convection-zone base moved 6% away from helioseismology; see that folder's README.

**Caution on attempt 1's numbers.** Attempt 1 had log L_nuc ≈ −1.65 against −2.00 with `tau_100`, a factor of about 2. Do not quote that as the atmosphere's effect: attempt 1's surface was failing to converge, so the gap mixes the table choice with numerical error. A clean test would compare `tau_100` against another stable boundary condition, for example `tau_10` or `atm_option = 'T_tau'`.

## Open questions

- **Atmosphere and opacity tables at low Teff.** An M dwarf at 0.3 Msun has Teff around 3,000–3,500 K. Check in the MESA docs that the `photosphere` atmosphere tables and `lowT_fa05_gs98` opacities cover that range. If not, the setting needs changing for the sweep and must be documented.
- **Same composition as the Sun.** Using solar composition for all masses is a controlled-comparison choice. It is not a claim about any particular observed M dwarf.

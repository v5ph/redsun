# 1.0M_solar: solar validation run

A 1 Msun model evolved to the solar age, compared against the BS05(OP) Standard Solar Model (build order steps 4 and 5).

## Running

```bash
source ~/Documents/GitHub/redsun/redsun-env.sh
cd ~/Documents/GitHub/redsun/inlists/1.0M_solar
./mk
./rn 2>&1 | tee run.log
```

Output is not committed (see `.gitignore`):

| Output | Contents |
|---|---|
| `LOGS_prezams/` | Part 1: pre-main sequence, 0 to 1 Myr |
| `LOGS_solar/` | Part 2: 1 Myr to 4.61 Gyr |
| `profile_solar_age.data` | Profile at termination. Used for validation and the fusion-profile figure (Q2). |

```bash
python analysis/fusion_profile.py inlists/1.0M_solar/profile_solar_age.data --out figures/fusion_solar.png
```

## Base

MESA r26.04.1, built with MESA SDK aarch64-macos-26.6.1.

Physics follows MESA's `star/test_suite/simplex_solar_calibration`. It has been adapted to a plain `star` run as follows:

- The astero/simplex fitting machinery is removed. Initial Y and Z are set directly instead of being fitted.
- The custom mesh function (`use_other_mesh_functions` with `x_ctrl(1:3)`) is removed, since it needs that test's `run_star_extras`. This run uses MESA's standard `run_star_extras`.
- `max_model_number` is raised from 1200 to 3000 in part 2, so the run is not cut off before the target age.
- A profile is written at termination.

## Settings changed from MESA defaults

| Setting | Value | Source / reason |
|---|---|---|
| `initial_mass` | 1.0 | Validation case |
| `initial_y` | 0.2725 | BS05(OP) Y_i, Bahcall, Serenelli & Basu (2005) Table 1 |
| `initial_z` | 0.0188 | BS05(OP) Z_i, same table |
| `kap_file_prefix` | `OP_gs98` | OP opacities with the GS98 mixture, matching BS05(OP) |
| `kap_lowT_prefix` | `lowT_fa05_gs98` | Low-T opacities, GS98 mixture. From MESA's solar test. |
| `new_net_name` | `pp_and_cno_extras.net` | Full pp chains and CNO cycles. From MESA's solar test. |
| `do_element_diffusion` and the `diffusion_*` block | on | BS05 includes element diffusion. Settings from MESA's solar test. |
| `atm_option` / `atm_table` | `table` / `photosphere` | From MESA's solar test |
| `max_age` | 4.61e9 yr | 4.57 Gyr after ZAMS plus about 40 Myr pre-MS, following MESA's solar test (`age_target`). **Cite a primary source for 4.57 Gyr.** |
| `mlt_Pturb_factor` | 1 | From MESA's solar test |
| `mesh_delta_coeff` | 2.0 (part 1), 0.5 (part 2) | Resolution. From MESA's solar test. |
| Timestep and tolerance controls | see inlists | From MESA's solar test |

## Left at MESA default (deliberately)

- **`mixing_length_alpha` = 2.0.** BS05(OP) uses alpha = 2.11. MLT alpha is specific to each code's convection formalism, so 2.11 does not carry over to MESA. A true solar model calibrates alpha and Y_i until L and R match the Sun. This run does not calibrate, so expect L and R to differ from solar by a few percent. Report the difference as a percentage. Calibration is a possible later refinement.
- Electron screening, EOS and nuclear rates: MESA defaults.

## Known simplifications

- `analysis/fusion_profile.py` uses the radius at each zone's outer boundary with the density at the zone centre. This causes small wiggles in dL/dr but does not move the peak.

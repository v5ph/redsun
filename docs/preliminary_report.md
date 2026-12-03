# Redsun*: Preliminary Report

**Solar validation model and first fusion-profile results**

**Date:** October 30, 2026, 1:10 PM
**Status:** Build order steps 1–5 complete (step 5 partial). No M-dwarf results yet; step 6 (0.30 Msun) is set up but not run.

---

## 1. Purpose

Redsun* studies nuclear fusion in M dwarfs (red dwarfs, ~0.2–0.6 Msun). Before any M-dwarf model can be trusted, the README requires one 1 Msun model checked against published solar reference values. This report covers that validation model only.

Everything here is a **reference baseline** for the M-dwarf runs. Nothing in this report is a finding about M dwarfs.

Labels follow README §12:
- **[Model]**: output of our MESA run
- **[Reference]**: a published or nominal value
- **[Calculation]**: derived by our analysis scripts
- **[Assumption]**: a modelling choice
- **[Interpretation]**: our reading of the results

---

## 2. Methods

### 2.1 Software

| Item | Value |
|---|---|
| MESA release | r26.04.1, at `~/mesa/mesa-26.04.1` |
| MESA SDK | aarch64-macos-26.6.1 (gfortran 15.2.0) |
| Platform | macOS 27.0.1, Apple Silicon (arm64), 24 GB RAM |
| Python | 3.14, with `mesa_reader` 0.4.0, NumPy, Matplotlib (repo `.venv/`) |
| Environment | `redsun-env.sh`. `SDKROOT` must stay **unset**: on macOS 27 any value breaks the SDK's C compiler. |

### 2.2 Model configuration

The full configuration is in `inlists/1.0M_solar/`, and every setting changed from MESA's defaults is listed with its source in `inlists/1.0M_solar/README.md`. In summary:

- **[Assumption]** The physics follows MESA's own solar-calibration test case (`star/test_suite/simplex_solar_calibration`), adapted to a plain `star` run:
  - OP opacities with the Grevesse & Sauval (1998) mixture (`OP_gs98`, `lowT_fa05_gs98`);
  - the `pp_and_cno_extras.net` reaction network;
  - element diffusion on;
  - `photosphere` atmosphere tables.
- **[Reference]** The initial composition is BS05(OP): Y_i = 0.2725, Z_i = 0.0188 (Bahcall, Serenelli & Basu 2005, Table 1).
- **[Assumption]** The run has two parts: pre-main-sequence to 1 Myr, then evolution to `max_age` = 4.61 Gyr. That age is 4.57 Gyr after the zero-age main sequence plus ~40 Myr of pre-main sequence, following MESA's solar test case.
- **[Assumption]** The mixing length is left at MESA's default, α = 2.0, and **not calibrated**. BS05's α = 2.11 is specific to its convection code.
- Electron screening, equation of state and nuclear reaction rates are MESA defaults.

### 2.3 Run statistics

| Item | Value |
|---|---|
| Wall time | 5 min 24 s for both parts (11:37:35–11:42:59, Oct 30, 2026) |
| Final model | Model 486 of part 2, 1,525 radial zones |
| Termination | `max_age` in both parts, as required |
| Disk usage | `LOGS_solar/` 90 MB, `LOGS_prezams/` 5.8 MB, final profile 9.0 MB |

### 2.4 Analysis definitions

These follow README §5. All are computed in `analysis/fusion_profile.py`.

| Quantity | Definition | Units |
|---|---|---|
| ε(r) | MESA `eps_nuc`: nuclear energy release per unit mass, net of reaction-neutrino losses | erg g⁻¹ s⁻¹ |
| q(r) | ρ(r) ε(r): volumetric power density | erg cm⁻³ s⁻¹; reported in W m⁻³ (× 0.1) |
| dL_nuc/dr | 4πr² ρ ε: nuclear luminosity per unit radius | erg s⁻¹ cm⁻¹ |
| L_nuc(r) | Σ ε dm from the centre outward: enclosed nuclear luminosity | erg s⁻¹ |

**[Assumption]** Each zone's outer-boundary radius is paired with its centre density. This causes small wiggles in dL/dr but does not move its peak.

---

## 3. Results

### 3.1 Validation against the Sun

Produced by `analysis/validate_solar.py`. Differences are (model − reference) / reference.

| Quantity | [Model] | [Reference] | Difference | Reference source |
|---|---|---|---|---|
| Luminosity L | 1.0260 L☉ | 1 L☉ | **+2.60%** | IAU 2015 nominal |
| Radius R | 0.99644 R☉ | 1 R☉ | **−0.36%** | IAU 2015 nominal |
| T_eff | 5819.6 K | 5772 K | **+0.82%** | IAU 2015 nominal |
| Convective-zone base R_cz | 0.71355 R☉ | 0.7138 R☉ | **−0.03%** | BS05(OP) |
| Surface helium Y_surf | 0.24479 | 0.243 | **+0.74%** | BS05(OP) |
| Surface metals Z_surf | 0.017108 | 0.0170 | **+0.64%** | BS05(OP) |
| Central helium Y_c | 0.64313 | 0.634 | **+1.44%** | BS05(OP) |
| Central metals Z_c | 0.019964 | 0.0202 | **−1.17%** | BS05(OP) |

Against helioseismic measurements, which are independent of any solar model (as quoted in BS05, Basu & Antia 2004):

| Quantity | [Model] | [Reference] | Difference |
|---|---|---|---|
| R_cz | 0.71355 R☉ | 0.713 ± 0.001 R☉ | **+0.08%** (within 1σ) |
| Y_surf | 0.24479 | 0.249 ± 0.003 | **−1.69%** (1.4σ low) |

Central conditions, for which no reference value has been sourced yet:

| Quantity | [Model] |
|---|---|
| Central temperature T_c | 1.5785 × 10⁷ K |
| Central density ρ_c | 155.12 g cm⁻³ |
| Central pressure P_c | 2.38 × 10¹⁷ dyn cm⁻² |
| Central hydrogen X_c | 0.3369 |
| Electron degeneracy parameter η_c | −1.52 (non-degenerate) |

**[Interpretation]**
- 7 of 8 quantities compared with BS05 or the nominal Sun agree within 1.5%.
- The convective-zone base, a structural quantity that depends on opacity, agrees with both BS05 and helioseismology to within 0.1%.
- Luminosity is the outlier at +2.6%. The likely cause is that α and Y_i were taken uncalibrated, and luminosity is very sensitive to Y_i. That explanation is a **hypothesis**; it has not been tested by calibrating.

### 3.2 Where fusion happens in the solar model

Produced by `analysis/fusion_profile.py`; figure at `figures/fusion_solar.png`.

| Quantity | [Calculation] |
|---|---|
| L_nuc / L_surface | 0.9999 |
| Peak of dL_nuc/dr | **0.0926 R☉** |
| Radius enclosing 50% of L_nuc | 0.1062 R☉ |
| Radius enclosing 90% of L_nuc | 0.1821 R☉ |
| Central power density q(0) | **269.2 W m⁻³** |
| pp-chain share of L_nuc | 98.55% |
| CNO-cycle share of L_nuc | 1.45% |

**[Interpretation]**
- **Local peak versus shell peak.** Both ε(r) and q(r) are highest at r = 0. q falls off faster than ε because density also falls outward. dL/dr, by contrast, peaks at 0.093 R☉, because shell volume grows as r². This is the distinction README §5 requires, and it now has numbers attached.
- **Fusion is centrally confined.** 90% of the nuclear power comes from inside 18% of the radius, which is under 0.6% of the star's volume.
- **The power density is low.** 269 W m⁻³ is about the heat output of a compost heap. The Sun is luminous because of its volume, not the intensity of its core.
- **L_nuc / L_surface = 0.9999.** At this age, fusion output matches the luminosity leaving the surface, so the model is in thermal equilibrium on the main sequence.

### 3.3 Evolution of the core over the run

**[Model]** Central hydrogen fraction at each saved profile in `inlists/1.0M_solar/LOGS_solar/`:

| Profile | Age (Gyr) | X_c |
|---|---|---|
| profile1 | 0.25 | 0.6929 |
| profile2 | 0.75 | 0.6546 |
| profile3 | 1.25 | 0.6157 |
| profile4 | 1.75 | 0.5763 |
| profile5 | 2.25 | 0.5363 |
| profile6 | 2.75 | 0.4957 |
| profile7 | 3.25 | 0.4543 |
| profile8 | 3.75 | 0.4120 |
| profile9 | 4.25 | 0.3687 |
| profile10 | 4.61 | 0.3369 |

**[Interpretation]** In the Sun, X_c falls by about 0.08 per Gyr. The Sun's core is radiative, so burned hydrogen is not replaced. This is the baseline for M-dwarf Q1 and Q5: in a fully convective M dwarf, convection should keep replenishing the core, so X_c should barely move. The stopping-rule section of `inlists/0.30M/README.md` estimates on the order of 10¹¹ yr to lower it by 0.1.

---

## 4. Conclusions

1. **The pipeline works end to end.** MESA builds and runs on this laptop in about 5 minutes per solar-type model, Python reads the output, and the figures and validation tables regenerate from committed scripts.
2. **The solar model is credible as a validation baseline.**
   - 7 of 8 quantities agree with BS05 or nominal solar values within 1.5%.
   - The convective-zone base matches helioseismology to 0.08%.
   - Luminosity is 2.6% high; this is documented and has a plausible, untested cause.
3. **The README's local-versus-shell distinction holds quantitatively for the Sun.** Volumetric power peaks at the centre, but the shell contribution peaks at 0.093 R☉. M-dwarf profiles will be compared against this result.
4. **No M-dwarf conclusions can be drawn yet.** All numbers above describe a 1 Msun star.

---

## 5. Limitations and open items

| Item | Status |
|---|---|
| T_c and ρ_c reference values | Not sourced. They are in the BS05(OP) model file, but Bahcall's site returned HTTP 403 to automated download. Download it manually into `data/`. |
| Neutrino-flux check | Not done. The profile records fusion *energy*, not the *number* of pp reactions. It needs reaction-rate columns added to `profile_columns.list` and a rerun. **Compare like with like:** BS05(OP) gives 5.99 × 10¹⁰ cm⁻² s⁻¹ for pp neutrinos alone; ~6.5 × 10¹⁰ is the total over all branches. |
| α and Y_i calibration | Not done, so L is +2.6%. Optional refinement. |
| 4.57 Gyr solar age | Currently rests on MESA's test case. Needs a primary citation. |
| pp/CNO split, P_c, η_c | Computed ad hoc for this report, not yet in a committed script. |
| Derived data in git | MESA output (`*.data`, `LOGS*/`) is gitignored by design. README §9 asks for compact derived tables to be kept, so save the validation and profile summaries as CSV in `data/`. |
| Atmosphere/opacity tables at M-dwarf T_eff (~3,000–3,500 K) | Coverage not yet confirmed in the MESA docs. Must be checked before the mass sweep. |

---

## 6. Data in the repository

Paths are relative to the repo root. Files marked *(not in git)* are regenerated by running the model; commands are in §7.

### Inputs (committed)

| Path | Contents |
|---|---|
| `inlists/1.0M_solar/inlist_prezams` | Part 1 configuration |
| `inlists/1.0M_solar/inlist_solar` | Part 2 configuration |
| `inlists/1.0M_solar/README.md` | Every non-default setting and its source |
| `inlists/1.0M_solar/profile_columns.list`, `history_columns.list` | Which quantities MESA writes |
| `data/bs05op_table1.csv` | BS05(OP) reference values, with citation |
| `inlists/0.30M/` | First M-dwarf run (step 6), set up but not run |

### Model output (not in git)

| Path | Contents | Useful for |
|---|---|---|
| `inlists/1.0M_solar/profile_solar_age.data` | Full radial structure at 4.61 Gyr: 1,525 zones, columns include `logT`, `logRho`, `logP`, `eps_nuc`, `pp`, `cno`, `eta`, `gradr`, `grada`, composition | Everything in §3.1–3.2 |
| `inlists/1.0M_solar/LOGS_solar/profile1–10.data` | Radial structure every 0.5 Gyr (ages in §3.3) | How the burning region changes over time |
| `inlists/1.0M_solar/LOGS_solar/history.data` | One row every 10 models: age, L, R, T_eff, central values | Time evolution of global properties |
| `inlists/1.0M_solar/LOGS_prezams/` | Pre-main-sequence contraction, 0–1 Myr | Not needed for the thesis |
| `inlists/1.0M_solar/run.log` | Full terminal output of the run | Diagnosing solver issues |

### Analysis and figures (committed)

| Path | Contents |
|---|---|
| `analysis/fusion_profile.py` | ε, q, dL/dr and L(r)/L_nuc for any profile; prints the §3.2 numbers |
| `analysis/validate_solar.py` | The §3.1 validation table |
| `figures/fusion_solar.png` | Fusion profile of the solar model at 4.61 Gyr |

**Suggested explorations with the existing data** (no new runs needed):
- Run `fusion_profile.py` on `LOGS_solar/profile1.data` through `profile10.data`. Does the dL/dr peak move outward as the core loses hydrogen?
- Plot T(r), ρ(r) and P(r) from `profile_solar_age.data` as the solar baseline for Q1.
- Plot `gradr` against `grada` to see the radiative core and convective envelope (the boundary is at 0.7136 R☉).

---

## 7. Reproducing these results

```bash
# Run the model (~5 min)
source ~/Documents/GitHub/redsun/redsun-env.sh
cd ~/Documents/GitHub/redsun/inlists/1.0M_solar
./mk
./rn 2>&1 | tee run.log

# Analysis (from the repo root, venv active)
cd ~/Documents/GitHub/redsun
source .venv/bin/activate
python analysis/validate_solar.py
python analysis/fusion_profile.py inlists/1.0M_solar/profile_solar_age.data --out figures/fusion_solar.png
```

---

## 8. Next steps

1. **Run the 0.30 Msun model** (build step 6) and produce `figures/fusion_0.30M.png`. This is the first M-dwarf result.
2. Add a structure-profile script (T, ρ, P and convective zones) for Q1 and deliverable 2.
3. Close the open items in §5, starting with the T_c/ρ_c references and the atmosphere-table check.
4. Mass sweep (build step 7): 0.20, 0.30, 0.34, 0.36, 0.45, 0.60 Msun.

---

## References

- Bahcall, J. N., Serenelli, A. M., & Basu, S. 2005, *New solar opacities, abundances, helioseismology, and neutrino fluxes*, ApJ, 621, L85. arXiv:astro-ph/0412440.
- Basu, S., & Antia, H. M. 2004, helioseismic R_cz and Y_surf, as quoted in Bahcall, Serenelli & Basu (2005). *Verify full bibliographic details before submission.*
- Grevesse, N., & Sauval, A. J. 1998, *Standard solar composition*, Space Sci. Rev., 85, 161.
- Prša, A., et al. 2016, *Nominal values for selected solar and planetary quantities: IAU 2015 Resolution B3*, AJ, 152, 41.
- MESA instrument papers: Paxton et al. 2011, 2013, 2015, 2018, 2019; Jermyn et al. 2023. MESA documentation: https://docs.mesastar.org/

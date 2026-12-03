# wd_0.6M: white dwarf contrast case

A 0.61 Msun carbon-oxygen white dwarf cooled from 46,000 K (surface) until its centre falls below 10^6 K.

**Why it is here.** It is a contrast case, not an M-dwarf model and not a main-sequence star. A white dwarf has no fusion and is held up by electron degeneracy pressure, not hot-gas pressure. Comparing it with the Sun and the 0.30 Msun model shows what the "gravity vs pressure" balance looks like when fusion is switched off.

## Running

```bash
source ~/Documents/GitHub/redsun/redsun-env.sh
cd ~/Documents/GitHub/redsun/inlists/wd_0.6M
./mk
./rn > run.log 2>&1
```

About 4 minutes on this laptop (219 models). Output: `LOGS/`, `profile_end.data`, `final.mod`.

## Base

Physics is MESA's `star/test_suite/wd_cool_0.6M`, unchanged. The starting model `co_wd_settled.mod` ships with that test case: a settled C/O white dwarf with a thin hydrogen layer, made by MESA's `make_co_wd` test.

Key physics, all from the test case:

| Setting | Value | Meaning |
|---|---|---|
| `use_Skye` | `.true.` | Equation of state built for dense, degenerate, crystallising matter |
| `atm_table` | `WD_tau_25` | Hydrogen atmosphere tables for cool white dwarfs (Rohrmann, Althaus & Kepler 2011) |
| `do_phase_separation` | `.true.` | Carbon and oxygen separate as the core freezes, releasing heat |
| `do_element_diffusion` | `.true.` | Heavy elements sink, light ones float |
| `log_center_temp_lower_limit` | 6 | Stop when the centre cools below 10^6 K |

## Differences from the test case

Bookkeeping only; no physics changed.

| Setting | Test case | This run | Reason |
|---|---|---|---|
| `max_model_number` | 1500 | 10000 | Avoid an early cut-off. The run needed 219. |
| `pgstar_flag` | `.true.` | `.false.` | No plot windows; runs in the background |
| `write_profile_when_terminate` | not set | `profile_end.data` | Profile for analysis |
| `src/run_star_extras.f90` | test-suite bookkeeping | MESA standard (empty) | The test suite's extras only check test results |
| `profile_columns.list`, `history_columns.list` | test case's | test case's | Same as the test, so the C/O columns are written |

The composition and opacities differ from the Sun and M-dwarf runs (`Zbase = 0.02`, Type 2 opacities). That is expected: a white dwarf's interior is carbon and oxygen, not the BS05 mixture.

## Result (Dec 3 2026)

| Quantity | Model |
|---|---|
| Mass | 0.611 Msun |
| Radius | 0.01203 Rsun (8,370 km, about 1.3 Earth radii) |
| Cooling age at stop | 9.81 Gyr |
| Surface temperature | 3,909 K |
| Luminosity | 3.0 × 10^-5 Lsun |
| Centre temperature | 9.9 × 10^5 K |
| Centre density | 4.1 × 10^6 g/cm^3 |
| Centre degeneracy η | 3,723 (strongly degenerate; the Sun's is −1.5) |
| Centre composition | 79% oxygen, 19% carbon |
| Fusion / surface luminosity | 2 × 10^-6 (no meaningful fusion) |

**Validity check to do:** compare the radius with an observed white dwarf of similar mass, e.g. 40 Eridani B (about 0.57 Msun, about 0.013 Rsun). Confirm the exact values and citation before using them.

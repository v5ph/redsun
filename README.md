# Redsun*

**A multiscale investigation of nuclear fusion in M-dwarf stars**

**Project type:** Undergraduate senior thesis in astrophysics  
**Primary tools:** MESA (stellar evolution), Python (analysis), published nuclear-reaction physics  
**Computing constraint:** One personal laptop; no cluster, GPU, or large-scale particle simulation assumed.

## 1. Research objective

Redsun* investigates how the internal environments of low-mass M-dwarf stars establish and sustain nuclear fusion, and how local stellar conditions affect the statistical likelihood of individual nuclear reactions.

The project links three levels of description:

1. **Macroscopic:** Gravity, hydrostatic structure, temperature, density, and convection.
2. **Statistical:** Particle energy distributions, reaction rates, and plasma screening.
3. **Microscopic:** Coulomb tunneling and the weak-interaction bottleneck of proton–proton fusion.

The central theme is how individually rare, probabilistic fusion reactions collectively support persistent stellar energy generation.

**Central research question:** How do the physical environments inside M dwarfs shape the spatial distribution and probability of proton–proton fusion, and how does this microscopic physics connect to sustained stellar energy output?

## 2. Boundaries of the project

**This is an analysis thesis, not a new stellar evolution code.** MESA supplies validated 1D stellar models. The thesis contribution is reproducible profile analysis, physically grounded reaction-rate calculations, and controlled comparisons across stellar masses.

**This is not an N-body plasma simulation.** A model following individual protons through billions of years of encounters is neither required nor scientifically appropriate for the core questions.

**This is not a quantum many-body simulation.** The project does not attempt to propagate a coherent wavefunction for an entire stellar plasma.

**Wave-packet interference and quantum coherence are explicitly exploratory under Q6 only.** They are literature-led or, at most, illustrated with a small, separate toy model. They are **not** required for completion, are **not** presumed important to stellar fusion rates, and will **not** be used to claim a new mechanism without evidence.

“Higher-dimensional” means initially **multivariable parameter space**—mass, radius, temperature, density, composition, time, and screening—not additional physical spatial dimensions.

## 3. Six research questions

The thesis has **five required questions (Q1–Q5)** and **one explicitly exploratory, optional question (Q6)**. The questions progress from stellar structure to nuclear-reaction physics and then to collective behavior.

### I. Stellar structure

**Q1.** How do M-dwarf stars establish and maintain the internal temperatures, densities, and pressures necessary for sustained nuclear fusion?

**Q2.** How do stellar mass, radial position, and convection influence the spatial distribution of nuclear energy generation, particularly across the fully convective boundary?

### II. Nuclear and particle physics

**Q3.** How do local temperature, density, and particle velocity distributions determine proton–proton fusion reaction rates?

**Q4.** How do quantum tunneling, electron screening, and the weak interaction influence the probability of successful proton–proton fusion?

### III. Statistical and collective behavior

**Q5.** How do individually rare, probabilistic nuclear reactions collectively produce stable stellar energy generation over astronomical timescales?

### IV. Exploratory quantum mechanics

**Q6 — EXPLORATORY ONLY; NOT REQUIRED FOR THESIS COMPLETION.** How might quantum wave-packet descriptions, interference, and coherence contribute to our understanding of proton–proton encounters, and under what conditions could these effects influence fusion probabilities?

Q6 is a literature-led theoretical extension; optionally it may include a small, illustrative 1D toy model. It **must not** become a simulation of the stellar plasma's many-body wavefunction or a claim that coherent wave packets govern stellar reaction rates. Negative or negligible coherence effects are valid conclusions.

## 4. Stellar sample and validation

- **Primary sample:** Main-sequence M dwarfs, approximately **0.2–0.6 solar masses**.
- **Transition of interest:** Near **0.35 solar masses**, where models transition from fully convective interiors to stars with radiative cores and convective envelopes; the exact boundary depends on model physics and composition.
- **Validation:** One **1 solar-mass** model, checked against suitable published solar reference values.
- **Comparison rule:** Use comparable evolutionary states for mass sweeps (e.g., fixed central hydrogen fraction or a justified age), and document that choice.

Fully convective does **not** mean uniform temperature, density, or fusion rate. Convection mixes composition efficiently while nuclear burning remains more centrally concentrated.

The project focuses on main-sequence M dwarfs, **not red-giant evolution**.

## 5. Physical framework

### Stellar structure

Hydrostatic equilibrium relates local pressure to overlying gravity:

\[
\frac{dP}{dr}=-\frac{Gm(r)\rho(r)}{r^2}.
\]

MESA provides profiles such as \(T(r)\), \(\rho(r)\), composition, convection indicators, and nuclear energy generation.

### Radial energy generation

Let \(\epsilon_{\mathrm{nuc}}(r)\) denote nuclear energy generation **per unit mass**. Then the local volumetric power density is

\[
q(r)=\rho(r)\epsilon_{\mathrm{nuc}}(r),
\]

and the nuclear luminosity produced per radial interval is

\[
\frac{dL_{\mathrm{nuc}}}{dr}=4\pi r^2\rho(r)\epsilon_{\mathrm{nuc}}(r).
\]

Distinguish the **local peak** in \(q(r)\) from the **shell-integrated peak** in \(dL_{\mathrm{nuc}}/dr\). Compute enclosed nuclear luminosity by integrating the latter. Do not conflate nuclear production with transported total luminosity when gravitational energy terms matter.

### Microscopic reaction rates

The thermal average of the reaction cross section is

\[
\langle \sigma v\rangle=\int_0^\infty \sigma(v)\,v\,f_{\mathrm{rel}}(v;T)\,dv.
\]

For two identical proton reactants,

\[
r_{pp}=\frac{1}{2}n_p^2\langle \sigma v\rangle,
\]

with screening corrections applied consistently with the chosen reaction-rate treatment.

The initial proton–proton reaction is

\[
p+p\rightarrow {}^2\mathrm{H}+e^++\nu_e.
\]

The reaction is rare not just because of Coulomb repulsion and tunneling but because forming deuterium requires a weak-interaction transition. The average waiting time for a particular proton to fuse is not the time between its electromagnetic encounters.

### Statistical interpretation

Individual nuclear reactions are probabilistic; the aggregate behavior of vast numbers of particles is statistically predictable. A Maxwellian thermal treatment and local thermodynamic conditions are the baseline, not a coherent, star-wide wave-packet model.

## 6. Required deliverables

1. **Validated solar reference run.** Record MESA version, model configuration, central conditions, radius and luminosity, plus quantitative deviations from published references.
2. **M-dwarf radial profiles.** Plot temperature, density, energy generation per mass, volumetric power density, \(dL_{\mathrm{nuc}}/dr\), and enclosed nuclear luminosity fraction.
3. **Mass sweep.** Compare several models from approximately 0.2 to 0.6 solar masses, including convection-zone boundaries and a justified comparison epoch.
4. **Nuclear-rate analysis.** Examine how local density, temperature, and composition map to pp-chain reaction rates. Where possible, isolate and compare screening corrections without double-counting those already present in MESA.
5. **Integrated interpretation.** Explain how rare microscopic events produce sustained, macroscopic energy generation and how the radial burning profile responds to structure.

**Optional, only after all required deliverables work:** a lightweight, idealized 1D wave-packet/tunneling visualization and/or literature critique for Q6. Neither is evidence of collective stellar coherence.

## 7. Laptop-first computational strategy

The research must remain feasible on a personal laptop.

- Use **1D MESA models** rather than 3D hydrodynamics or particle tracking.
- Begin with **one solar validation model** and **one 0.3-solar-mass model** before launching a sweep.
- Use a **small, staged mass grid** (for example 0.20, 0.30, 0.34, 0.36, 0.45, 0.60 solar masses), refining only if necessary.
- Run simulations **sequentially**, and limit output cadence to the profiles required for analysis.
- Use **NumPy, SciPy, Matplotlib, and mesa_reader** for local post-processing.
- Perform reaction-rate integrals on modest precomputed temperature/density grids; interpolate for visualization rather than recomputing every integral.
- Prefer **analytic estimates and published rate prescriptions** over full Schrödinger collision solvers.
- If an exploratory quantum example is attempted, use only a **small 1D model** with explicit limitations. No large Hilbert spaces, 3D quantum wavefunction propagation, or GPU dependence.
- Track wall time, memory footprint, and output disk usage. Reduce resolution or sweep size before increasing computational complexity.
- Use documented or advisor-approved remote resources only as a fallback, not as a prerequisite.

**Hardware policy:** No core thesis result may depend on a cluster, paid cloud compute, specialized GPU, or following individual particles.

## 8. Build order and completion gates

1. **Install MESA / SDK.** Record environment and toolchain versions; confirm test-suite compilation and installation.
2. **Run an unmodified MESA test case.** Confirm usable history and profile outputs.
3. **Read one profile in Python.** Inspect available column names and units rather than assuming them.
4. **Generate the first solar figure.** Plot \(q(r)\), \(dL_{\mathrm{nuc}}/dr\), and integrated nuclear luminosity fraction.
5. **Validate the solar model.** Report explicit percentage differences; ensure the model's age, composition, and assumptions are comparable to the reference.
6. **Run a 0.3-solar-mass main-sequence case.** Confirm stellar structure and nuclear-rate outputs.
7. **Complete the mass sweep.** Record convection boundaries and match evolutionary states.
8. **Add nuclear-rate sensitivity analysis.** Test a narrow, defensible parameter set; check screening treatment.
9. **Write results, limitations, and discussion.**
10. **Only then assess Q6.** If time, hardware, or physical justification is insufficient, document them as future work and stop.

**Stop rule:** Exploratory tasks must never delay validation, essential profiles, or thesis writing.

## 9. Methods and reproducibility

The final methods section must state:

- MESA release and SDK/toolchain versions.
- Initial mass, composition/metallicity, model age or central hydrogen fraction, stopping conditions, mesh and timestep controls, and output cadence.
- Which default physics choices were kept and which were changed.
- The definition and units of every reported quantity, especially `eps_nuc` and volumetric power density.
- How radial shell rates were calculated and integrated.
- Which nuclear reaction rates and screening treatments were used.
- Convergence and sensitivity checks appropriate to laptop resources.
- Figure-generation commands and reproducible input files.

Commit configuration files and analysis scripts. Exclude large MESA `LOGS/` and `photos/` directories from Git, but retain compact derived tables and the metadata necessary to regenerate figures.

## 10. Suggested repository structure

```text
redsun/
  README.md
  inlists/           # MESA configurations, by mass and experiment
  analysis/          # Python readers, rate calculations, figures
  data/              # Small derived/reference datasets
  figures/           # Generated figures; never edit by hand
  thesis/            # Draft chapters and bibliography
  exploratory/       # Optional wave-packet notes/toy models only
```

## 11. Literature and reference starting points

- MESA instrument papers (Paxton et al.) and [MESA documentation](https://docs.mesastar.org/).
- Bahcall, Serenelli & Basu (2005), Standard Solar Model results for validation.
- Adelberger et al. (2011), *Solar fusion cross sections II*.
- Acharya et al. (2025), *Solar fusion III: New data and theory for hydrogen-burning stars*.
- Kippenhahn & Weigert, *Stellar Structure and Evolution*.
- Christensen-Dalsgaard, *Solar structure and evolution*.

Verify exact bibliography metadata and reference-model compatibility before submission.

## 12. Instructions for contributors and coding agents

- Preserve the central M-dwarf fusion-profile thesis; **do not quietly convert it into an advanced quantum-computing project**.
- Do not reintroduce a custom stellar structure solver or full particle simulation.
- Treat **Q6 as explicitly exploratory and optional**, not core claims or milestones.
- Do not confuse quantum tunneling with guaranteed fusion, or particle encounters with successful nuclear reactions.
- Do not call a fully convective star physically uniform.
- Label assumptions, calculations, measured/model outputs, and speculative ideas separately.
- Prioritize the next blocking executable milestone over more planning.
- All required experiments must run within a personal laptop's practical limits.
- Report numerical validation quantitatively rather than using vague statements such as “good agreement.”

**Definition of success:** A reproducible, physically defensible undergraduate thesis that explains how M-dwarf stellar structure shapes local nuclear fusion rates and how those local rates yield sustained stellar power—without requiring high-performance computing.

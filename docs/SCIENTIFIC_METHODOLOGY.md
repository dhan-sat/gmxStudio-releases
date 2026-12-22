# Scientific Methodology & Validation Standards

## 1. Force-Field & Water Model Compatibility

gmxStudio enforces strict non-bonded and water-model compatibility rules before invoking `gmx pdb2gmx` or `gmx grompp`. It never silently substitutes force fields or mixes incompatible combination rules across biomolecule and ligand topologies.

| Force Field | Family | Resolution | Recommended Water | Electrostatics / VdW Cutoff | Primary Reference |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `amber99sb-ildn` | AMBER | All-atom | `tip3p`, `tip4pew` | PME 1.0 nm / Cut-off 1.0 nm (`EnerPres`) | Lindorff-Larsen et al., *Proteins* 2010 |
| `charmm27` / `charmm36` | CHARMM | All-atom | `tips3p`, `tip3p` | PME 1.2 nm / `Force-switch` 1.0–1.2 nm (`DispCorr=no`) | Bjelkmar et al., *JCTC* 2010; Huang et al., *Nat. Methods* 2017 |
| `gromos54a7` | GROMOS | United-atom | `spc`, `spce` | PME 1.4 nm / Cut-off 1.4 nm (`EnerPres`) | Schmid et al., *Eur. Biophys. J.* 2011 |
| `oplsaa` | OPLS-AA | All-atom | `tip3p`, `tip4p`, `spce` | PME 1.0 nm / Cut-off 1.0 nm (`EnerPres`) | Kaminski et al., *JPCB* 2001 |
| `martini3` | Martini | Coarse-grained | `W` | Reaction-Field (`epsilon_r=15`) 1.1 nm / 1.1 nm | Souza et al., *Nat. Methods* 2021 |

## 2. Ensemble Control & Integration Defaults

- **Energy Minimisation**: Steepest descent (`steep`), `emtol = 1000.0 kJ mol^-1 nm^-1`, `emstep = 0.01 nm`, Verlet buffer scheme.
- **NVT Equilibration**: Velocity-rescaling stochastic thermostat (`V-rescale`, Bussi et al., *J. Chem. Phys.* 2007), `tau_t = 0.1 ps`, separate `Protein` and `Non-Protein` coupling groups, heavy-atom position restraints (`-DPOSRES`), `dt = 0.002 ps` with `LINCS` (`h-bonds`).
- **NPT Equilibration**: Stochastic cell rescaling barostat (`C-rescale`, Bernetti & Bussi, *J. Chem. Phys.* 2020) on GROMACS ≥ 2021 (`Berendsen` fallback only on legacy GROMACS < 2021), `tau_p = 2.0 ps`, `ref_p = 1.0 bar`, `refcoord_scaling = com`. Semi-isotropic coupling (`xy` coupled, `z` independent) is provided for membrane bilayers.
- **Production MD**: Canonical/isobaric-isothermal sampling using `V-rescale` + `Parrinello-Rahman` (or `C-rescale`), `continuation = yes` from the NPT `.cpt` checkpoint, `LINCS` (`lincs_iter = 1`, `lincs_order = 4`), PME (`pme_order = 4`, `fourierspacing = 0.16 nm`).
- **Scientific Guardrails**: `validate_mdp_params()` flags Berendsen thermostats/barostats in production MD, timesteps > 2 fs in all-atom MD without HMR, mismatched `tc-grps`/`ref_t` lengths, deprecated `group` cutoff schemes, and `C-rescale` on GROMACS < 2021.

## 3. Native GROMACS vs. External Plugin Methodologies

- **Native GROMACS**: Position-restrained MD, Steered MD / Pulling (`pull = yes`), Umbrella Sampling + `gmx wham`, REMD (`gmx_mpi -multidir -replex`), Alchemical FEP/TI + `gmx bar`, Thermal Unfolding / Simulated Annealing, Multi-Replica Ensembles.
- **Hybrid (Native Engine + External System Builder)**: Coarse-Grained Martini 3 (`martinize2` + `insane.py`), Complex Membrane-Protein Bilayers (`CHARMM-GUI` / `insane.py` / `Packmol`), Small-Molecule Ligands (`ACPYPE`/GAFF2, CGenFF, ATB, LigParGen).
- **External Plugin / Fork Required**: Metadynamics / Well-Tempered Metadynamics (PLUMED-patched GROMACS), Constant-pH MD (GROMACS-CpHMD / `phbuilder`), Accelerated MD (aMD/GaMD external patch or OpenMM/AMBER).

## 4. Provenance & Reproducibility

Every simulation project writes `project.json` recording the exact GROMACS version string, force field, water model, every executed command with exit code and duration, and SHA-256 file checksums for generated topologies, `.mdp` inputs, coordinates, and energy outputs.

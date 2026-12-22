# gmxStudio User Guide

## 1. Suite Navigation (18 Modules)

gmxStudio organizes the complete MD lifecycle into 12 sequential views accessible from the left navigation sidebar:

1. **Dashboard**: Displays detected GROMACS version, SIMD/GPU capabilities, installed force fields, CPU/RAM/GPU hardware summary, and quick-launch shortcuts.
2. **New Simulation**: Initializes a provenance-tracked project workspace (`00_input/` through `09_figures/`, `mdp/`, `logs/`, `project.json`), system type (Soluble Protein, Protein-Ligand, Protein-Protein, Nucleic Acid, Membrane-Protein, Amyloid/Aggregate, Peptide, Martini CG), and Guided vs. Advanced mode.
3. **Structure Preparation**: Imports PDB, GRO, mmCIF/CIF, MOL2, or SDF files; diagnoses missing heavy atoms, chain breaks, alternate conformations (`altloc`), disulfide bond candidates (SG–SG ≤ 2.5 Å), waters, ions, and ligands; applies chain filtering, altloc resolution, and pH-aware protonation state naming (`HID`/`HIE`/`HIP`/`ASH`/`GLH`/`LYN`); and exports a GROMACS-ready PDB.
4. **Force Field Config**: Selects AMBER, CHARMM, GROMOS, OPLS-AA, or Martini 3 force fields and water models, validates compatibility against system components (nucleic acids, lipids, ligands), invokes `gmx pdb2gmx`, and provides a `.top`/`.itp` topology inspector showing total charge and molecule counts.
5. **System Builder**: Configures simulation box geometry (`dodecahedron`, `cubic`, `triclinic`, `octahedron`), solvent padding, solvation box (`gmx solvate`), charge neutralization and physiological salt concentration (`gmx genion`), and optional membrane bilayer composition/orientation settings.
6. **Simulation Parameters**: Tabbed configuration for **A. Energy Minimisation**, **B. NVT Equilibration**, **C. NPT Equilibration**, and **D. Production MD**. Guided mode loads peer-reviewed presets; Advanced mode exposes the full `.mdp` text with live scientific validation.
7. **Advanced Simulation**: Lists all 12 advanced methodologies with explicit `NATIVE_GROMACS`, `HYBRID_EXTERNAL_TOPOLOGY`, and `EXTERNAL_PLUGIN` classifications, plus built-in generators for PLUMED Well-Tempered Metadynamics (`plumed.dat`) and SLURM HPC batch scripts.
8. **Simulation Monitor**: Displays live CPU/RAM/GPU utilization, progress bar, real-time `gmx` stdout/stderr logs, and process controls (`Pause` via `SIGSTOP`, `Resume` via `SIGCONT`, and `Terminate` via `SIGTERM`).
9. **Molecular Visualisation**: Interactive 3D viewer supporting Backbone Trace, Cartoon/Secondary Structure, Ball-and-Stick, Van der Waals (CPK), Surface Envelope, and Ligand/Contacts representations, residue highlighting, 300-DPI snapshot export, and one-click launch in UCSF ChimeraX.
10. **Trajectory Analysis**: Runs real GROMACS analyses (`RMSD`, `RMSF`, `Rg`, `SASA`, `H-bonds`, `Energy/T/P/Density`, `MSD/Diffusion`, `PCA`, `Clustering`, and ChimeraX `.cxc` export) and saves 300-DPI PNG figures in `09_figures/` and raw `.xvg`/`.csv` tables in `08_analysis/`.
11. **Project Manager**: Displays complete `project.json` provenance (GROMACS version, stage status, command audit trail) and exports/imports portable `.tar.gz` project archives.
12. **Settings**: Switches between Dark and Light scientific themes, audits external plugin availability (`plumed`, `martinize2`, `acpype`, `obabel`, `chimerax`, `vmd`, `sbatch`), and provides one-line distro installation commands.

## 2. Headless CLI Usage (HPC & Automation)

For remote Linux servers or batch workflows without a graphical display:

```bash
# Inspect environment
gmxstudio-cli env

# Run a complete automated workflow (Prep -> Topology -> Box -> Solvate -> Ions -> EM -> NVT -> NPT -> Prod -> Analysis)
gmxstudio-cli run \
  --input examples/ala10_helix.pdb \
  --workspace ./runs \
  --name Ala10_Demo \
  --ff amber99sb-ildn \
  --water tip3p \
  --box dodecahedron \
  --padding 1.0 \
  --salt 0.15 \
  --nvt-ps 10 \
  --npt-ps 10 \
  --prod-ps 100
```

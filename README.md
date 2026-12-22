# gmxStudio

**An Integrated Software Suite for Molecular Dynamics, Docking, and Structural Analysis**

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25491136.svg)](https://doi.org/10.5281/zenodo.25491136)
[![Version](https://img.shields.io/badge/Version-3.8.0-0D9488.svg)](CHANGELOG.md)
[![Platform: Linux](https://img.shields.io/badge/Platform-Ubuntu%20%7C%20Debian%20Linux-E95420.svg)](packaging/deb/build_deb.sh)
[![Engine: GROMACS](https://img.shields.io/badge/Engine-GROMACS%202022--2026-2563EB.svg)](https://www.gromacs.org/)
[![License: Proprietary Academic](https://img.shields.io/badge/License-Free%20for%20Academic%20Research-1D4ED8.svg)](LICENSE)

**gmxStudio** is a native Linux software suite (`PySide6` / `PyOpenGL`) that unifies end-to-end **GROMACS** all-atom and **Martini 3** coarse-grained molecular dynamics, **AutoDock Vina / GNINA / Smina** molecular docking, sequence/chemistry modeling, depth-buffered **OpenGL 3D visualization**, **44-metric automated trajectory analysis**, live **CPU / RAM / Intel XPU / NVIDIA / AMD GPU** telemetry, and **SLURM / PBS HPC** script export inside a single reproducible workspace.

---

## Interface Gallery

| Project Initialization & Guided Workflow | Online Database Search (RCSB PDB, AlphaFold DB, PubChem) |
| :---: | :---: |
| ![New Simulation Project](docs/screenshots/01_new_simulation.jpg) | ![Structure & Ligands](docs/screenshots/02_structure_ligands.jpg) |

| Molecular Docking (AutoDock Vina / GNINA / Smina) | Modeling, Sequence Alignment & Mutation Workbench |
| :---: | :---: |
| ![Molecular Docking](docs/screenshots/03_molecular_docking.jpg) | ![Modeling & Chemistry](docs/screenshots/04_modeling_chemistry.jpg) |

| Autonomous Batch Pipeline (`ps` / `ns` / `µs` Auto-Steps) | Advanced Sampling & SLURM / PBS HPC Export |
| :---: | :---: |
| ![Autonomous Batch Pipeline](docs/screenshots/05_batch_pipeline.jpg) | ![Advanced & HPC](docs/screenshots/06_advanced_hpc.jpg) |

| Hardware Auto-Tuning, OpenSYCL/CUDA/ROCm & Settings |
| :---: |
| ![Settings & Hardware Profile](docs/screenshots/07_settings_hardware.jpg) |

---

## Complete Feature Overview

### 1. All-Atom & Martini 3 Coarse-Grained MD Pipeline
- **Autonomous Batch Pipeline & Manual Step-by-Step Control**: Enter target durations directly in **`ps`, `ns`, or `µs`**—gmxStudio automatically computes exact `nsteps` and balanced trajectory/energy write strides from the active timestep (`0.002 ps` all-atom / `0.02 ps` Martini 3) and executes `Topology → Box → Solvate → Ions → EM → NVT → NPT → Production MD` hands-free (`-maxwarn 0`).
- **Full Martini 3 CGMD Support (`martinize2` + `martini3001.ff`)**:
  - Automatic managed download and installation of `martini3001.ff` and `vermouth`/`martinize2`.
  - **Built-In Pure-Python Secondary Structure Assignment**: If `mkdssp` is missing or incompatible (e.g., Ubuntu 24.04 DSSP v4), gmxStudio dynamically parses PDB `HELIX`/`SHEET` records and computes exact per-residue backbone φ/ψ Ramachandran dihedrals + β-turn detection (`H`/`E`/`T`/`C`) instead of collapsing structures to all-coil (`-ss C`).
  - **Configurable Elastic Network (ElNeDyn)**: Applies `-elastic -ef 500 -el 0.5 -eu 0.9 -ea 0 -ep 0` by default to preserve native folds, with a configurable force constant (`100–2,000 kJ/mol/nm²`) and one-click toggle to disable for IDPs or de novo folding studies.
  - **Martini 3-Safe Electrostatics & Barostat**: Automatically configures Reaction-Field (`rcoulomb = 1.1`, `rvdw = 1.1`, `epsilon_r = 15`), `C-rescale` pressure coupling, and `-DPOSRES` macro guards when `posre.itp` is absent.
- **Strict All-Atom Force Fields**: Supports `amber99sb-ildn`, `charmm36`, `charmm27`, `gromos54a7`, `oplsaa`, and custom `GMXLIB` force fields with strict water-model compatibility enforcement (no silent water swaps) and protein–ligand complex merging (`ACPYPE`).

### 2. Intelligent GPU / XPU & OpenMP Hardware Auto-Tuning
- **Cross-Vendor Accelerator Support**: Native support for **Intel Arc / oneAPI OpenSYCL (`DPC++`)**, **NVIDIA CUDA**, **AMD ROCm/HIP**, and **OpenCL**, plus real-time **CPU / RAM / XPU-GPU** radial gauges and sparkline telemetry (including rootless Linux DRM `fdinfo` and `xpu-smi` / `nvidia-smi`).
- **3-Tier GPU Task-Assignment Step-Down**: Detects virtual sites / triangle constraints (e.g., Martini 3) up front and launches directly with `-nb gpu -bonded gpu -update cpu` so your GPU stays active instead of dropping to CPU. If any stage rejects a task flag, gmxStudio steps down gracefully (`-nb gpu -bonded gpu -update cpu` → `-nb gpu -update cpu` → `-nb cpu` only as a last resort).
- **Hardware Execution Mode (`Auto` / `Force GPU` / `Force CPU`)**:
  - **Auto Mode (default)**: Reads exact particle counts from the active `.gro` file; systems below the configurable threshold (default `3,000` atoms/beads, editable in **Settings**) run on CPU OpenMP/SIMD with automatic small-system thread capping (`≤4` threads `<500` atoms, `≤8` threads `<2,000` atoms) to eliminate per-step GPU dispatch overhead, while production-scale systems automatically offload to GPU.
  - **Checkpoint Continuation Safety**: `continue_production_from_checkpoint()` respects execution mode, atom counts, Martini 3 virtual sites, and 3-tier GPU step-down.

### 3. Structure Preparation, Online Databases & Modeling
- **Direct Scientific Database Search**: Query and download directly from **RCSB PDB**, **AlphaFold DB**, **PubChem 3D**, and **RCSB CCD** with pinned-DNS anti-SSRF HTTPS protection and official host allowlisting.
- **Automated Structure Diagnostics & Cleaning**: Single-model extraction, altloc/insertion-code preservation, missing-atom/chain-break diagnostics, hydrogen/water/HETATM stripping, and post-prep routing directly to Manual MD, Batch Pipeline, Docking, or HPC export.
- **Modeling & Chemistry Workbench**: FASTA extraction, pairwise Needleman-Wunsch global sequence alignment, backbone point-mutation template generation with 3D preview, quality/protonation checks, ligand library & QSAR descriptors, and export-only enhanced sampling templates (Umbrella Sampling, SMD, REMD, FEP/TI, Metadynamics/PLUMED).

### 4. Molecular Docking
- **Multi-Engine Support**: Built-in orchestration for **AutoDock Vina**, **GNINA (CNN)**, and **Smina** with Open Babel Gasteiger charge preparation (no silent zero-charge fallback), automatic binding-site pocket detection, multi-molecule SDF splitting, empirical score reporting in `kcal/mol` (never fabricated `Ki`/`Kd`), CSV export, 3D pose inspection, and direct handoff to GROMACS complex MD.

### 5. Depth-Buffered OpenGL 3D Viewer
- Hardware-accelerated `QOpenGLWidget` + PyOpenGL viewport (24-bit depth buffer, 4× MSAA) with secondary-structure-aware protein cartoons (α-helix ribbons, β-sheet strands with arrowheads, coil tubes), translucent VdW/SAS surfaces, depth-aware 3D ray-sphere atom picking, 2-atom distance measurement (Å), solvent/ion visibility toggles, and trajectory scrubbing with Solute Centering and Kabsch Backbone Alignment.

### 6. Automated 44-Metric Trajectory Analysis & Export
- **3-Stage Automatic PBC Unwrapping**: Automatically runs `gmx trjconv -pbc whole` → `-pbc nojump` → `-pbc mol -center` → `-fit rot+trans` before structural metrics (feeding `traj_pbc_whole.xtc` to RMSD/RMSF/Rg/FEL/SASA/contacts and `traj_pbc_nojump.xtc` to `msd_diffusion`).
- **All-Atom & Martini 3 Auto-Group Resolution**: Dynamically resolves `Backbone`/`C-alpha` vs. Martini 3 `BB` beads via `gmx make_ndx` with zero hardcoded index numbers.
- **Publication-Ready Outputs**: High-resolution Matplotlib PNG plots plus automatic **`analysis_summary.json`** and **`analysis_summary.csv`** summary tables saved in `08_analysis/`.

### 7. Protein Aggregation, IDP Ensemble & Multi-Replica Workbench (New in v3.7.0)
- **Amyloid & Protein–Protein Interface Analysis**: Intermolecular hydrogen bonds, per-residue inter-chain contact maps and aggregation-interface hotspot ranking, intra- vs. inter-chain salt-bridge occupancy, and inter-chain minimum/COM distance distributions.
- **Secondary Structure & Hydrophobic Exposure**: Time-resolved $\beta$-sheet / $\alpha$-helix / turn / coil evolution and total vs. hydrophobic SASA exposure tracking.
- **IDP Ensemble Geometry & Conformational Transitions**: Radius of gyration ($R_g$), end-to-end distance ($R_{ee}$), Flory ratio ($R_{ee}/R_g$), normalized asphericity $\Delta$, and GROMOS clustering with Markov state-transition matrices.
- **Multi-Replica Launch & Convergence**: Launch $1\text{–}10$ independent velocity-seeded production replicas directly from the Batch Pipeline and quantify sampling convergence via pooled SEM, split-half drift, and pairwise Jensen–Shannon divergence (JSD).

### 8. Graphical Dynamics, 11-Mode FEL Visualizer & 3D Ramachandran Studio (New in v3.8.0)
- **Graphical Dynamics Multi-Plot Explorer**: Dedicated `.xvg` cards (H-Bonds, Ramachandran, PCA Eigenvalues, PCA Projection, RMSD, RMSF, Gyrate) with one-click single plot and **4-panel statistical Multi-Plot** (Raw Profile, Color-Coded Flexibility/Regime Regions, Frequency Distribution Histogram, Raw vs. Smoothed Trend Analysis).
- **6-Mode Free Energy Landscape (`.xpm`) Visualizer**: Interactive **3D-Surface** (with projected base contour), **3D-Wireframe**, **Cool-warm 3D-Gradient**, **2D-Heatmap**, **2D-Contour**, and **Autoscaled 2D-Filled Contour** with live Gaussian smoothing ($\sigma$), custom colormaps, contour levels, axis/colorbar label editors, and 300/600 DPI PNG/SVG/PDF export.
- **3D Ramachandran Landscape Mapper**: Interactive `3D Landscape` (3D density surface + projected Glycine/Proline/Other scatter), `2D Scatter`, and `2D Density` views from `rama.xvg` or direct PDB parsing.
- **Pre-Parameterized Ligand `.zip` Bundle Import**: Direct one-click import of SwissParam / CGenFF / CHARMM-GUI / ACPYPE `.zip` archives (auto-extracting `.itp` + converting `.pdb` → `.gro` without requiring ACPYPE).
- **Native Windows 10/11 Support**: Cross-platform hardware telemetry, Windows `gmx.exe` / Conda / MSYS2 discovery, and automated Windows x64 Nuitka standalone `.zip` and Inno Setup `.exe` installer builds.

### 9. Reproducible Scientific Benchmark Suite & Source-Code Audit Guide (New in v3.7.0)
- **`benchmarks/run_benchmarks.py`**: Protocol-level all-atom CLI equivalence checks, Martini 3 folded vs. IDP verification, heavy-atom redocking RMSD harness ($\le 2.0\text{ \AA}$), and hardware auto-tuning crossover audit (explicitly treating the 3,000-atom threshold as a configurable empirical heuristic).
- **`docs/SCIENTIFIC_AUDIT_GUIDE.md`**: Direct source-code map for independent scientific and engineering peer review.

### 9. HPC Export, Reproducibility & Cryptographic Integrity
- **SLURM & PBS Script Generator**: Generates ready-to-submit cluster batch scripts with Martini 3-aware GPU flags (`-nb gpu -bonded gpu -update cpu` vs. `-nb gpu -pme gpu -bonded gpu`).
- **Reproducible Provenance**: Portable `project.json` (Schema v2) with relative paths, SHA-256 checksums, crash-resilient `JobManager` (`jobs.json`), and a full **Reproducible Command Log** for methods sections and peer review.
- **Cryptographically Signed Releases**: Official binary `.deb` releases are compiled with Nuitka `--standalone` and signed with the author's **Ed25519** private key (`gmxstudio --verify`).

---

## Quick Install (Ubuntu / Debian)

Download the latest signed `.deb` from the [GitHub Releases](https://github.com/dhan-sat/gmxStudio-releases/releases) page and install:

```bash
sudo apt-get update
sudo apt-get install -y ./gmxstudio_3.8.0_amd64.deb
gmxstudio --version
gmxstudio
```

Verify package checksums and cryptographic integrity:

```bash
sha256sum -c SHA256SUMS.txt
gmxstudio --verify
```

---

## Academic Citation

If you use **gmxStudio** in your research or publications, please cite it using the official Zenodo DOI ([`https://doi.org/10.5281/zenodo.25491136`](https://doi.org/10.5281/zenodo.25491136)), click **Cite this repository** in GitHub, run `gmxstudio --cite`, or open **Help → Cite gmxStudio** inside the app:

**APA:**
> Sateesh, D. (2026). *gmxStudio* (Version 3.8.0) [Computer software]. https://doi.org/10.5281/zenodo.25491136

**BibTeX:**
```bibtex
@software{sateesh_2026_gmxstudio,
  author       = {Dhananjay Sateesh},
  title        = {gmxStudio: An Integrated Software Suite for Molecular Dynamics, Docking, and Structural Analysis},
  version      = {3.8.0},
  year         = {2026},
  publisher    = {GitHub / Zenodo},
  doi          = {10.5281/zenodo.25491136},
  url          = {https://doi.org/10.5281/zenodo.25491136},
  license      = {Proprietary (Free for Academic & Non-Commercial Research)}
}
```

When publishing results generated with gmxStudio, please also cite the underlying scientific engines used:
- **GROMACS**: Abraham MJ et al. (2015) *SoftwareX* 1–2:19–25. https://doi.org/10.1016/j.softx.2015.06.001
- **Martini 3** (if used): Souza PCT et al. (2021) *Nature Methods* 18:382–388. https://doi.org/10.1038/s41592-021-01098-3
- **AutoDock Vina** (if used): Eberhardt J et al. (2021) *J. Chem. Inf. Model.* 61:3891–3898. https://doi.org/10.1021/acs.jcim.1c00203
- **Open Babel** (if used): O'Boyle NM et al. (2011) *J. Cheminform.* 3:33. https://doi.org/10.1186/1758-2946-3-33
- **UCSF ChimeraX** (if used): Meng EC et al. (2023) *Protein Sci.* 32:e4792. https://doi.org/10.1002/pro.4792

---

## License

Copyright © 2026 **Dhananjay Sateesh**. All Rights Reserved.  
Licensed under **Proprietary — Free for Academic & Non-Commercial Research Only** (a commercial license is required for industry or for-profit use). Dynamically links to **PySide6** (`LGPL-3.0`); see [`THIRD_PARTY_NOTICES.txt`](THIRD_PARTY_NOTICES.txt) and [`LICENSE`](LICENSE).

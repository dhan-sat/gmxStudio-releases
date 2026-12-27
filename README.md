# gmxStudio

**An Integrated Software Suite for Molecular Dynamics, Docking, and Structural Analysis**

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25491136.svg)](https://doi.org/10.5281/zenodo.25491136)
[![Version](https://img.shields.io/badge/Version-4.0.0-0D9488.svg)](CHANGELOG.md)
[![Platforms](https://img.shields.io/badge/Platforms-Linux%20%7C%20Windows%2010%2F11%20%7C%20Android-E95420.svg)](https://github.com/dhan-sat/gmxStudio-releases/releases)
[![Engine: GROMACS](https://img.shields.io/badge/Engine-GROMACS%202022--2026-2563EB.svg)](https://www.gromacs.org/)
[![License: Proprietary Academic](https://img.shields.io/badge/License-Free%20for%20Academic%20Research-1D4ED8.svg)](LICENSE)

**gmxStudio** is a cross-platform computational biophysics software suite (`PySide6` / `PyOpenGL` desktop + **Android Remote Companion**) for **Ubuntu/Debian Linux**, **CentOS / RHEL / Rocky / AlmaLinux / Fedora**, **Windows 10/11**, and **Android 7.0+** that lets you design, launch, configure, and monitor molecular simulations **at your workstation or on the go from your phone**. It unifies end-to-end **GROMACS** all-atom and **Martini 3** coarse-grained molecular dynamics, **gmxDock-T** (built-in internal-coordinate grid, 4D ensemble, covalent, 3D FFT & experimental heuristic PLIF) and **AutoDock Vina / GNINA / Smina** molecular docking, sequence and chemistry modeling, high-contrast depth-buffered **OpenGL 3D molecular visualization**, **44-metric automated trajectory analysis**, an overhauled 12-module **IDP Polymer Physics & Amyloid Aggregation Studio**, an **11-mode Free Energy Landscape (FEL) & Graphical Dynamics Studio**, a **Multi-Tab GROMACS File & Code Editor**, live **CPU / RAM / Disk / Intel XPU / NVIDIA / AMD GPU** telemetry, **full-suite Android remote control**, and **SLURM / PBS HPC** script export inside a single reproducible workspace.

## Interface Gallery (v4.0.0 Native Dockable Workbench & Remote Companion)

![gmxStudio v4.0.0 Native QDockWidget Workbench Showcase](docs/screenshots/00_workbench_showcase.png)

| Dashboard (Dark Theme) | Dashboard (Light Theme) |
| :---: | :---: |
| ![Dashboard Dark](docs/screenshots/01_dashboard_dark.png) | ![Dashboard Light](docs/screenshots/02_dashboard_light.png) |

| Advanced & HPC (Live Alchemical FEP Protocol) | Molecular Docking & Virtual Screening |
| :---: | :---: |
| ![Advanced & HPC FEP](docs/screenshots/03_advanced_hpc_fep.png) | ![Molecular Docking](docs/screenshots/04_molecular_docking.png) |

| Side-by-Side Split Native QDockWidgets | Tabified Native Dock Group (`Docked` / `Tabbed`) |
| :---: | :---: |
| ![Side-by-Side Split Modules](docs/screenshots/05_split_docked_modules.png) | ![Tabified Dock Group](docs/screenshots/06_tabified_dock_group.png) |

| Floating Native Module Window (`Floating` / `Re-Dock`) |
| :---: |
| ![Floating Module Window](docs/screenshots/07_floating_module_window.png) |

## Complete Feature Overview

### 1. Native `QDockWidget` Dynamic Workbench & Live Telemetry Dashboard
- **All 18 Modules Fully Dockable**: Every module, the Navigation sidebar, Execution Console, and Project Inspector is a native `QDockWidget` (`AllowNestedDocks | AllowTabbedDocks | GroupedDragging`) supporting drag-to-float, side-by-side and top-to-bottom splitting, tabifying, live resizing, and safe close (closing a floating module re-docks it cleanly without stopping running jobs).
- **Live Dock State & Layout Persistence**: Each module title bar shows its live `Docked`, `Tabbed`, or `Floating` state alongside quick `Split` and `Float`/`Re-Dock` buttons, with workspace presets and multi-monitor layout save/restore (`~/.config/gmxstudio/layouts.json`).
- **Project & Session Hub**: Quick-load dropzone for `.pdb`/`.gro`/`.tpr`/`.xtc` files, Recent Sessions and Active/Queued GROMACS Jobs tables, live CPU / RAM / Storage / GPU telemetry, collapsible navigation rail, and neutral Dark and Light themes.

### 2. All-Atom & Martini 3 Coarse-Grained MD Pipeline
- **Autonomous Batch Pipeline & Manual Step-by-Step Control**: Enter target durations directly in **`ps`, `ns`, or `µs`**—gmxStudio automatically computes exact `nsteps` and balanced trajectory/energy write strides from the active timestep (`0.002 ps` all-atom / `0.02 ps` Martini 3) and executes `Topology → Box → Solvate → Ions → EM → NVT → NPT → Production MD` hands-free (`-maxwarn 0`).
- **Full Martini 3 CGMD Support (`martinize2` + `martini3001.ff`)**:
  - Automatic managed download and installation of `martini3001.ff` and `vermouth`/`martinize2`.
  - **Built-In Pure-Python Secondary Structure Assignment**: If `mkdssp` is missing or incompatible (e.g., Ubuntu 24.04 DSSP v4), gmxStudio dynamically parses PDB `HELIX`/`SHEET` records and computes exact per-residue backbone φ/ψ Ramachandran dihedrals + β-turn detection (`H`/`E`/`T`/`C`) instead of collapsing structures to all-coil (`-ss C`).
  - **Configurable Elastic Network (ElNeDyn)**: Applies `-elastic -ef 500 -el 0.5 -eu 0.9 -ea 0 -ep 0` by default to preserve native folds, with a configurable force constant (`100–2,000 kJ/mol/nm²`) and one-click toggle to disable for IDPs or de novo folding studies.
  - **Martini 3-Safe Electrostatics & Barostat**: Automatically configures Reaction-Field (`rcoulomb = 1.1`, `rvdw = 1.1`, `epsilon_r = 15`), `C-rescale` pressure coupling, and `-DPOSRES` macro guards when `posre.itp` is absent.
- **Strict All-Atom Force Fields & Ligand `.zip` Import**: Supports `amber99sb-ildn`, `charmm36`, `charmm27`, `gromos54a7`, `oplsaa`, and custom `GMXLIB` force fields with strict water-model compatibility enforcement, protein–ligand complex merging (`ACPYPE`), and one-click zip-slip-checked import of pre-parameterized SwissParam / CGenFF / CHARMM-GUI / ACPYPE `.zip` bundles (with pure-Python `.pdb` → `.gro` conversion).

### 3. Intelligent GPU / XPU & OpenMP Hardware Auto-Tuning
- **Cross-Vendor Accelerator Support**: Native support for **Intel Arc / oneAPI OpenSYCL (`DPC++`)**, **NVIDIA CUDA**, **AMD ROCm/HIP**, and **OpenCL**, plus real-time **CPU / RAM / XPU-GPU** telemetry across Linux and Windows.
- **3-Tier GPU Task-Assignment Step-Down**: Detects virtual sites and triangle constraints (e.g., Martini 3) up front and launches directly with `-nb gpu -bonded gpu -update cpu` so your GPU stays active instead of dropping to CPU. If any stage rejects a task flag, gmxStudio steps down gracefully (`-nb gpu -bonded gpu -update cpu` → `-nb gpu -update cpu` → `-nb cpu` only as a last resort).
- **Hardware Execution Mode (`Auto` / `Force GPU` / `Force CPU`)**:
  - **Auto Mode (default)**: Reads exact particle counts from the active `.gro` file; systems below the configurable threshold (default `3,000` atoms/beads, editable in **Settings**) run on CPU OpenMP/SIMD with automatic small-system thread capping (`≤4` threads `<500` atoms, `≤8` threads `<2,000` atoms) to eliminate per-step GPU dispatch overhead, while production-scale systems automatically offload to GPU.
  - **Checkpoint Continuation Safety**: `continue_production_from_checkpoint()` respects execution mode, atom counts, Martini 3 virtual sites, and 3-tier GPU step-down.

### 4. Structure Preparation, Online Databases & Modeling
- **Direct Scientific Database Search**: Query and download directly from **RCSB PDB**, **AlphaFold DB**, **PubChem 3D**, and **RCSB CCD** with pinned-DNS anti-SSRF HTTPS protection and official host allowlisting.
- **Automated Structure Diagnostics & Cleaning**: Single-model extraction, altloc/insertion-code preservation, missing-atom/chain-break diagnostics, hydrogen/water/HETATM stripping, and post-prep routing directly to Manual MD, Batch Pipeline, Docking, or HPC export.
- **Modeling & Chemistry Workbench**: FASTA extraction, pairwise Needleman-Wunsch global sequence alignment, backbone point-mutation template generation with 3D preview, quality/protonation checks, ligand library & QSAR descriptors, and export-only enhanced sampling templates (Umbrella Sampling, SMD, REMD, FEP/TI, Metadynamics/PLUMED).

### 5. Molecular Docking & Virtual Screening (`gmxDock-T` & External Engines)
- **Built-in `gmxDock-T` Internal-Coordinate Engine** (zero external binary required):
  - **Receptor Preparation & 3D Pocket Finder**: Deliberate solvent policies (`strip_all`, `keep_conserved` bridging waters with $B \le 35\,\text{\AA}^2$ and $\ge 2$ polar contacts within $3.5\,\text{\AA}$, or `keep_all`), metal and cofactor retention toggles, and a vectorized 3D rolling-probe **Pocket Finder** reporting cavity volume ($\text{\AA}^3$), buriedness, hydrophobic ratio, druggability score, and lining residues.
  - **5-Channel 3D & 4D Receptor Grid Maps**: Precomputed trilinearly interpolated 3D scalar potentials (`vdw_heavy`, `vdw_h`, `elec`, `hbond`/metal coordination, and `hydrophobic`) with 4D stacking across multiple receptor conformations (crystal states or GROMACS MD frames) for induced-fit docking.
  - **Kinematic Tree & BPMC + L-BFGS-B Sampling**: Spanning internal-coordinate kinematic tree with Tarjan bridge/ring detection (zero bond-length distortion), Rodrigues torsion-space forward kinematics, Biased Probability Monte Carlo (preferred dihedral wells + 4D state jumps) paired with `L-BFGS-B` local minimization, configurable `Effort`, multi-seed `Repeats`, and $1.5\,\text{\AA}$ RMSD clustering.
  - **Physics Decomposition, Experimental 3D PLIF Geometric Index (Not Trained ML) & Hitlist Thresholding**: Term-by-term score breakdown (`vdw`, `elec`, `hbond`, `hydrophobic`, `entropy`, `internal_clash`, `covalent_restraint`) visible on hover, paired with an 18-feature experimental deterministic heuristic 3D PLIF feature index (not trained ML) and optional hitlist `Cutoff` filtering.
  - **Specialized Modes**: Standard small-molecule, **4D Ensemble (Induced Fit)**, **Covalent Tether** (e.g., `A:145:SG`), **Peptide / Macrocycle**, and **Protein-Protein (3D FFT)** global shape + electrostatics search across SO(3) Fibonacci rotations.
- **External Engine Orchestration**: Seamless support for **AutoDock Vina**, **GNINA (CNN)**, and **Smina** with Open Babel Gasteiger charge preparation (no silent zero-charge fallback), optional experimental heuristic 3D PLIF feature scoring (not trained ML), multi-molecule SDF library splitting, empirical score reporting (never fabricated `Ki`/`Kd`), ranked CSV export, 3D pose inspection, and direct ACPYPE handoff to GROMACS complex MD.

### 6. High-Contrast OpenGL 3D Molecular Viewer & Workspace Tree
- Hardware-accelerated `QOpenGLWidget` + PyOpenGL viewport (24-bit depth buffer, 4× MSAA, jet-black scientific canvas) with vibrant secondary-structure protein cartoons (magenta α-helix ribbons, gold β-sheet strands with arrowheads, silver coil tubes), glossy `Na+` / `Cl-` ion spheres, ball-and-stick ligands, translucent VdW/SAS surfaces, depth-aware 3D ray-sphere atom picking, 2-atom distance measurement (Å), solvent/ion visibility toggles, and trajectory scrubbing with Solute Centering and Kabsch Backbone Alignment.
- Integrated left **Workspace Hierarchy Tree & Object / Ligand Inspector** categorizing protein chains, ligands, water, and counter-ions with live atom/residue counts.

### 7. Automated 44-Metric Trajectory Analysis & Export
- **3-Stage Automatic PBC Unwrapping**: Automatically runs `gmx trjconv -pbc whole` → `-pbc nojump` → `-pbc mol -center` → `-fit rot+trans` before structural metrics (feeding `traj_pbc_whole.xtc` to RMSD/RMSF/Rg/FEL/SASA/contacts and `traj_pbc_nojump.xtc` to `msd_diffusion`).
- **All-Atom & Martini 3 Auto-Group Resolution**: Dynamically resolves `Backbone`/`C-alpha` vs. Martini 3 `BB` beads via `gmx make_ndx` with zero hardcoded index numbers.
- **Publication-Ready Outputs**: High-resolution Matplotlib PNG plots plus automatic **`analysis_summary.json`** and **`analysis_summary.csv`** summary tables saved in `08_analysis/`.

### 8. Protein Aggregation, IDP Ensemble & Multi-Replica Workbench
- **Amyloid & Protein–Protein Interface Analysis**: Intermolecular hydrogen bonds, per-residue inter-chain contact maps and aggregation-interface hotspot ranking, intra- vs. inter-chain salt-bridge occupancy, and inter-chain minimum/COM distance distributions.
- **Secondary Structure & Hydrophobic Exposure**: Time-resolved $\beta$-sheet / $\alpha$-helix / turn / coil evolution and total vs. hydrophobic SASA exposure tracking.
- **IDP Ensemble Geometry & Conformational Transitions**: Radius of gyration ($R_g$), end-to-end distance ($R_{ee}$), Flory ratio ($R_{ee}/R_g$), normalized asphericity $\Delta$, and GROMOS clustering with Markov state-transition matrices.
- **Multi-Replica Launch & Convergence**: Launch $1\text{–}10$ independent velocity-seeded production replicas directly from the Batch Pipeline and quantify sampling convergence via pooled SEM, split-half drift, and pairwise Jensen–Shannon divergence (JSD).
- **v4.0.0 IDP Polymer Physics & Amyloid Nucleation Studio (12 Trajectory Modules + 3-Tab UI)**: Per-frame chain-chain oligomer size distribution ($N_{\max}(t)$, weight-average $\langle N \rangle_w(t)$, nucleation half-time $t_{50}$), C$\alpha$ Flory scaling exponent ($\nu$) with **Das–Pappu Diagram of States** (FCR, NCPR, $f_+$, $f_-$, R1–R5), Q-tensor inter-chain **cross-$\beta$ nematic order parameter ($P_2$)** and parallel vs. antiparallel strand registry, aromatic $\pi\text{–}\pi$ stacking and composite 0–100 aggregation hotspot ranking, protocol presets, live 6-card KPI strip, automated **6-panel 250 DPI master manuscript figure**, and one-click Markdown report export.

### 9. Graphical Dynamics, 11-Mode FEL Visualizer, SHAM Merger & File Editor
- **8 Metric-Specific 4-Panel Graphical Dynamics Dashboards**: Dedicated `.xvg` cards for **Hydrogen Bonds**, **Ramachandran**, **PCA Eigenvalues**, **PCA Projection**, **RMSD Trajectory**, **RMSF Analysis**, **Gyrate**, and **SASA**, each offering one-click interactive Single Plot and tailored 4-panel statistical Multi-Plots.
- **11-Mode Free Energy Landscape (`.xpm`) Visualizer & 12 Colormaps**: Interactive `3D Surface`, `3D Surface with Contours`, `3D Wireframe`, `3D Tri-Surface`, `3D Contour Surface`, `3D Gradient Surface`, `3D Scatter Plot`, `2D Heatmap`, `2D Block Plot`, `2D Contour Plot`, and `2D Filled Contour`, with range-preserving Gaussian smoothing ($\sigma$), 5th–95th percentile Auto-Scale, live Energy Statistics bar, `.csv`/`.txt`/`.npy` matrix export, and 300/600 DPI PNG/SVG/PDF export.
- **3D Ramachandran Landscape Mapper**: Interactive `3D Landscape` (3D density surface + projected Glycine/Proline/Other scatter), `2D Scatter`, and `2D Density` views from `rama.xvg` or direct PDB parsing.
- **SHAM & Multi-Format CV Merger**: Merge any two Collective Variable files (`.xvg`, NAMD `.csv`/`.txt`, whitespace `.dat`), execute `gmx sham` dynamically via detected GROMACS on Linux or Windows, and open the resulting `.xpm` directly in the FEL Visualizer.
- **Multi-Tab GROMACS File & Code Editor**: Native multi-tab editor for `.mdp`, `.top`, `.itp`, `.gro`, `.ndx`, Python, Shell/SLURM, and `.log` files with syntax highlighting, unsaved/saved/bookmark gutter markers, Find & Replace, Go to Line, Toggle Comment, Duplicate Line, Word Wrap, Font Zoom, and bracket matching.

### 10. Reproducible Scientific Benchmarks, HPC Export & Cryptographic Integrity
- **Scientific Benchmark Suite & Audit Guide**: `benchmarks/run_benchmarks.py` and `docs/SCIENTIFIC_AUDIT_GUIDE.md` provide protocol-level all-atom CLI equivalence checks, Martini 3 folded vs. IDP verification, heavy-atom redocking RMSD checks ($\le 2.0\text{ \AA}$), and hardware auto-tuning crossover audits.
- **SLURM & PBS Script Generator**: Generates ready-to-submit cluster batch scripts with Martini 3-aware GPU flags (`-nb gpu -bonded gpu -update cpu` vs. `-nb gpu -pme gpu -bonded gpu`).
- **Reproducible Provenance & Signed Releases**: Portable `project.json` (Schema v2) with relative paths, SHA-256 checksums, crash-resilient `JobManager` (`jobs.json`), full Reproducible Command Log, Ed25519-signed standalone Linux `.deb` packages (`gmxstudio --verify-integrity`), and automated Windows x64 PyInstaller `.exe` installer and portable `.zip` releases.


### 11. Full-Suite Mobile Remote Companion (Run Simulations on the Go) & Academic Workstation Security
- **Run, Configure & Monitor Simulations Anywhere (`Android 7.0+` APK)**: Pair your Android phone with your Linux or Windows workstation to control the entire gmxStudio suite on the go through a **6-tab Full-Suite Remote Controller**:
  1. **MD Pipeline & Custom MDP**: Configure and launch full 6-stage Batch Autopilot pipelines (force field, water model, box type, padding, ionic strength, neutralization, temperature, pressure, timestep `dt`, EM/NVT/NPT steps, production `ns`, 1–10 independent replicas, GPU/CPU/XPU mode, Martini elastic network) or execute individual `EM`, `NVT`, `NPT`, and `Production` stages with custom thermostat, barostat, constraints, cutoff, and `emtol`.
  2. **Project & Structure Prep**: Create or open projects on your workstation, fetch structures directly from **RCSB PDB**, **AlphaFold DB**, or **PubChem 3D**, and trigger `pdb2gmx` or Box/Solvate/Ions builds remotely.
  3. **Molecular Docking**: Configure engine (`vina`, `gnina`, `smina`, `gmxdock`), docking mode (`standard`, `ensemble_4d`, `covalent`, `peptide`, `protein_protein_fft`), exhaustiveness, num modes, energy range, grid box dimensions/center, pH, water policy, repeats, and ML rescoring, then launch docking runs from your phone.
  4. **44-Metric Trajectory Analysis**: Trigger domain presets (`protein_core`, `protein_ligand`, `membrane`, `idp_aggregation`, `full_44_metrics`) or hand-pick individual metrics with optional `.tpr`/`.xtc`/`.edr` path overrides.
  5. **v4.0 IDP & Aggregation Studio**: Launch protocol presets (`Amyloid Aβ40/Aβ42 Oligomer`, `Tau PHF Fibril`, `IDP Monomer Ensemble`, `Full 12-Module Suite`) with configurable contact cutoff and stride.
  6. **HPC, Hardware & Live Console**: Inspect live workstation console tails, monitor real-time CPU / RAM / GPU utilization and active job progress/status in the **Jobs** tab, switch desktop workbench views, adjust GPU/theme/auto-advance settings, generate SLURM/PBS/SGE/LSF cluster scripts, and **Pause / Resume / Stop** active jobs with one tap.
- **Strict Opt-In Academic Workstation Security (Disabled by Default)**: Remote sync is **OFF by default** in **Settings → Account, License & Remote Mobile Companion** so university and HPC workstations emit zero outbound companion traffic unless explicitly enabled.
- **Zero Inbound Ports & Strictly Allowlisted Execution**: Uses outbound-only TLS 443 connections (no listening sockets, no SSH/RDP exposure, no institutional firewall changes). Optional remote control enforces a strict **18-action typed simulation allowlist** (arbitrary shell execution is blocked), 60-second command expiry, and single-use replay-nonce verification.
- **Email-Bound Academic Licensing**: Hardware-bound Ed25519 `.gmxlic` activation with in-app academic license request and automated email delivery.

## Download, Installation & Verification (v4.0.0)

Download official release packages and checksums from **[GitHub Releases (v4.0.0)](https://github.com/dhan-sat/gmxStudio-releases/releases/tag/v4.0.0)** or the **[gmxStudio Project Page](https://dhan-sat.github.io/gmxStudio-releases/)**.

Both standalone Linux and Windows distributions bundle **`PySide6`**, **`PyOpenGL`**, **`MDAnalysis`**, **`Biopython`**, **`psutil`**, and **`cryptography`** out of the box.

### Ubuntu / Debian Linux (`amd64`)

1. **GROMACS Prerequisite**: Keep your existing GROMACS installation (including custom GPU / Intel oneAPI SYCL / NVIDIA CUDA / AMD ROCm builds in `/usr/local/gromacs`—gmxStudio automatically prioritizes custom GPU builds over `/usr/bin/gmx` and keeps `gromacs` in Debian `Suggests:` so your engine is never overwritten). If GROMACS is not installed yet:
   ```bash
   sudo apt-get update && sudo apt-get install -y gromacs
   ```
2. **Download**: Download `gmxstudio_4.0.0_amd64.deb` and `SHA256SUMS.txt` from [GitHub Releases](https://github.com/dhan-sat/gmxStudio-releases/releases/tag/v4.0.0).
3. **Verify, Install & Launch** (Open Babel, AutoDock Vina, and FFmpeg are installed automatically by `apt`):
   ```bash
   sha256sum -c SHA256SUMS.txt
   sudo apt-get update
   sudo apt-get install -y ./gmxstudio_4.0.0_amd64.deb
   gmxstudio --version
   gmxstudio --verify-integrity
   gmxstudio
   ```

### CentOS / RHEL / Rocky Linux / AlmaLinux / Fedora (`.rpm`)

1. **Download**: Download `gmxstudio-4.0.0-1.x86_64.rpm` and `SHA256SUMS.txt` from [GitHub Releases](https://github.com/dhan-sat/gmxStudio-releases/releases/tag/v4.0.0).
2. **Verify, Install & Launch** (uses Python-version-neutral `/usr/share/gmxstudio` and weak `Recommends:` dependencies so installation never fails on minimal CentOS/RHEL repos without EPEL):
   ```bash
   sha256sum -c --ignore-missing SHA256SUMS.txt
   sudo dnf install -y ./gmxstudio-4.0.0-1.x86_64.rpm
   # On CentOS 7 / legacy yum systems:
   # sudo yum localinstall -y ./gmxstudio-4.0.0-1.x86_64.rpm
   gmxstudio --version
   gmxstudio
   ```
   Optional scientific backends (`gromacs`, `openbabel`, `autodock-vina`, `dssp`, `ffmpeg`) can be installed with 1 click inside the **Startup Dependency Manager**, which uses `dnf`/`yum` and automatically falls back to gmxStudio's self-managed user-space `micromamba` environment when packages are absent from base CentOS repos.

### Windows 10 / 11 (`x64`)

1. **Download**: From [GitHub Releases](https://github.com/dhan-sat/gmxStudio-releases/releases/tag/v4.0.0), download either:
   - **Installer**: `gmxStudio-4.0.0-win64-setup.exe` (recommended — adds Start Menu & optional Desktop shortcut), or
   - **Portable ZIP**: `gmxStudio-4.0.0-win64-portable.zip` (extract anywhere, no admin rights required),
   along with `SHA256SUMS-win64.txt`.
2. **Verify Checksum (PowerShell)**:
   ```powershell
   Get-FileHash .\gmxStudio-4.0.0-win64-setup.exe -Algorithm SHA256
   Get-Content .\SHA256SUMS-win64.txt
   ```
3. **Install & Launch**: Run `gmxStudio-4.0.0-win64-setup.exe` (or extract the portable ZIP and launch `gmxStudio.exe`). On first launch, the **Startup Dependency Manager** detects native Windows, Conda, or WSL GROMACS installations and helps configure optional backends (`martinize2`, AutoDock Vina, Open Babel).


### Android Remote Companion (`.apk`)

1. **Download**: Download `gmxStudio-Remote-v4.0.0-android.apk` and `gmxStudio-Remote-v4.0.0-android.apk.sha256` from [GitHub Releases (v4.0.0)](https://github.com/dhan-sat/gmxStudio-releases/releases/tag/v4.0.0).
2. **Install**: Transfer or download the APK on Android 7.0+ (API 24+), allow installation from your browser/files app, and sign in with the same email address used to activate gmxStudio Desktop.
3. **Pair**: On your desktop workstation, open **Settings → Account, License & Remote Mobile Companion** and opt in to **Enable Remote Mobile Companion** (monitor-only or allowlisted control).

## Step-by-Step Usage Guide

1. **Check Your Engine (`Settings`)**: Confirm your detected GROMACS executable (or browse to a custom `gmx` binary), select your preferred hardware mode (**Auto**, **Force GPU**, or **Force CPU**), and toggle Light/Dark theme.
2. **Start a Workspace (`New Simulation`)**: Choose a project directory and name, then select **All-Atom** (`AMBER`, `CHARMM`, `GROMOS`, `OPLS-AA`) or **Martini 3 Coarse-Grained MD**.
3. **Load or Fetch Structures (`Structure & Ligands`)**: Search **RCSB PDB**, **AlphaFold DB**, or **PubChem 3D** directly, or import local `.pdb`, `.gro`, `.cif`, or pre-parameterized ligand `.zip` bundles (SwissParam, CGenFF, CHARMM-GUI, ACPYPE) and run one-click structure cleaning.
4. **Optional Docking (`Molecular Docking`)**: Choose deliberate water/metal/cofactor settings, run the 3D **Find Pockets** cavity detector (or auto-detect a co-crystallized ligand), select **gmxDock-T** (Standard, 4D Ensemble, Covalent Tether, Peptide, or 3D FFT Protein-Protein) or **AutoDock Vina / GNINA / Smina**, inspect ranked physics + 3D PLIF experimental heuristic PLIF poses in 3D, and hand the top complex directly to GROMACS MD.
5. **Run Autonomous MD (`Batch Pipeline`)**: Enter target durations directly in `ps`, `ns`, or `µs` (exact `nsteps` and write strides are computed automatically) and run `Topology → Box → Solvate → Ions → EM → NVT → NPT → Production MD` hands-free while monitoring live CPU/RAM/GPU telemetry.
6. **Inspect in 3D (`3D Viewer (OpenGL)`)**: Load `prod.gro` + `prod.xtc`/`.trr` (plays via bundled `MDAnalysis` or automatic `gmx trjconv` fallback), browse protein chains, ligands, ions (`ION`), and solvent (`W`), measure atom distances (Å), align backbones, and export MP4 trajectory movies.
7. **Analyze & Plot (`Trajectory Analysis`, `Aggregation & IDP`, `Dynamics & FEL Studio`)**: Run automated 3-stage PBC unwrapping and 44 metrics (JSON/CSV + PNG), multi-replica Aggregation & IDP convergence, 11-mode `.xpm` Free Energy Landscapes, 3D Ramachandran maps, and 300/600 DPI publication-ready exports.
8. **Run & Monitor on the Go (`Android Remote Companion`)**: Install `gmxStudio-Remote-v4.0.0-android.apk` on Android, sign in with your activated academic email, opt in under desktop **Settings → Account, License & Remote Mobile Companion**, and open **Full Suite Control** to launch pipelines, docking, analysis, or IDP studies and watch live console & job telemetry from anywhere.

## Academic Citation

If you use **gmxStudio** in your research or publications, please cite it using the official Zenodo DOI ([`https://doi.org/10.5281/zenodo.25491136`](https://doi.org/10.5281/zenodo.25491136)), click **Cite this repository** in GitHub, run `gmxstudio --cite`, or open **Help → Cite gmxStudio** inside the app:

**APA:**
> Sateesh, D. (2026). *gmxStudio* (Version 4.0.0) [Computer software]. https://doi.org/10.5281/zenodo.25491136

**BibTeX:**
```bibtex
@software{sateesh_2026_gmxstudio,
  author       = {Dhananjay Sateesh},
  title        = {gmxStudio: An Integrated Software Suite for Molecular Dynamics, Docking, and Structural Analysis},
  version      = {4.0.0},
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

## License

Copyright © 2026 **Dhananjay Sateesh**. All Rights Reserved.  
Licensed under **Proprietary — Free for Academic & Non-Commercial Research Only** (a commercial license is required for industry or for-profit use). Dynamically links to **PySide6** (`LGPL-3.0`); see [`THIRD_PARTY_NOTICES.txt`](THIRD_PARTY_NOTICES.txt), [`LICENSE`](LICENSE), and the [Privacy Policy](https://dhan-sat.github.io/gmxStudio-releases/privacy.html).

# gmxStudio v3.6.0 — Release Notes

**Zenodo Archive & Official DOI:** [https://doi.org/10.5281/zenodo.25491136](https://doi.org/10.5281/zenodo.25491136)

## Highlights in v3.6.0

### Martini 3 Coarse-Grained MD & Fold Stability
- **Pure-Python Secondary Structure Inference**: When `mkdssp` is missing or incompatible (e.g., Ubuntu 24.04 DSSP v4), gmxStudio automatically reads PDB `HELIX`/`SHEET` records and computes exact per-residue φ/ψ Ramachandran dihedrals + β-turn detection (`H`/`E`/`T`/`C`) for `martinize2` instead of collapsing structures to uniform coil (`-ss C`).
- **Configurable Elastic Network (ElNeDyn)**: Applies `-elastic -ef 500 -el 0.5 -eu 0.9 -ea 0 -ep 0` by default to preserve native folds, with an adjustable force constant (`100–2,000 kJ/mol/nm²`) and toggle in both **Force Field** and **Autopilot** (uncheckable for IDPs / folding studies).
- **Martini 3 Production Stability**: Uses `C-rescale` barostat, Reaction-Field electrostatics, and automatic `-DPOSRES` macro guarding when `posre.itp` is absent.

### OpenSYCL / Intel oneAPI, CUDA & ROCm GPU Auto-Tuning
- **3-Tier GPU Task-Assignment Step-Down**: Detects virtual sites / triangle constraints up front and launches with `-nb gpu -bonded gpu -update cpu`, keeping Intel Arc OpenSYCL / CUDA / ROCm GPUs active instead of dropping straight to `-nb cpu`.
- **Hardware Execution Mode (`Auto` / `Force GPU` / `Force CPU`)**: In `Auto` mode, reads exact particle counts from `.gro` files so small systems (`<3,000` atoms/beads, configurable in **Settings**) run on CPU OpenMP/SIMD with automatic thread capping (`≤4` threads `<500` atoms, `≤8` threads `<2,000` atoms) to avoid per-step GPU dispatch overhead, while production-scale systems automatically offload to GPU.
- **Checkpoint Resume Protection**: `continue_production_from_checkpoint()` now respects execution mode, atom count, Martini 3 virtual sites, and 3-tier GPU step-down.

### Automated Trajectory Post-Processing & UI Polish
- **3-Stage Automatic PBC Unwrapping**: Runs `-pbc whole` → `-pbc nojump` → `-pbc mol -center` → `-fit rot+trans` before structural metrics (`traj_pbc_whole.xtc` for RMSD/RMSF/Rg/FEL/SASA/contacts; `traj_pbc_nojump.xtc` for `msd_diffusion`).
- **Dynamic Martini 3 `BB` Index Resolution & Robust `.xvg` Parsing**: Eliminates empty-group and array-shape errors across all 44 catalog metrics.
- **Publication-Ready Export**: Automatically saves `analysis_summary.json` and `analysis_summary.csv` alongside PNG plots in `08_analysis/`.
- **UI & Theme Fixes**: Fixed `ps`/`ns`/`µs` duration-to-steps sync, Light-theme contrast, Docking panel horizontal layout, Structure search table column widths, XPU telemetry gauge label truncation, and license/DOI consistency across About, `CITATION.cff`, and `--cite`.

## Verification & Citation
```bash
sha256sum -c SHA256SUMS.txt
sudo apt-get install -y ./gmxstudio_3.6.0_amd64.deb
gmxstudio --verify
gmxstudio --cite
```
Cite as: **Sateesh, D. (2026). *gmxStudio* (Version 3.6.0) [Computer software]. https://doi.org/10.5281/zenodo.25491136**

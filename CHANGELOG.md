# Changelog

All notable changes to **gmxStudio** are documented in this file.

## [3.8.0] — 2026-12-22
### Added
- **Unified Desktop UI Overhaul (`gmxstudio/gui/main_window.py`, `mol_viewer.py`, `views_setup.py`)**:
  - Top horizontal scrollable stage tab strip across all 18 workflow modules paired with a default side-by-side **Form Controls | Live GROMACS Execution Console** split (switchable to bottom panel or collapsible, plus optional collapsible left sidebar).
  - High-contrast **OpenGL 3D Molecular Viewer** with jet-black scientific canvas, vibrant secondary-structure cartoon ribbons (magenta helices, gold beta-sheets, silver coils), glossy `Na+` / `Cl-` ion spheres, ball-and-stick ligands, and a left **Workspace Hierarchy Tree + Object & Ligand Inspector**.
  - Upgraded **Dashboard** header with a live digital clock/date pill, live CPU / RAM / Disk utilization pills, and expanded module quick-launch cards.
- **Dynamics & FEL Studio (`gmxstudio/gui/dynamics_studio_view.py`, `gmxstudio/core/plotting_studio.py`)**:
  - **8 Metric-Specific 4-Panel Graphical Dynamics Dashboards**: Dedicated `.xvg` cards for Hydrogen Bonds, Ramachandran, PCA Eigenvalues, PCA Projection, RMSD Trajectory, RMSF Analysis, Gyrate, and SASA with one-click Single Plot and tailored 4-panel statistical Multi-Plots.
  - **11-Mode Free Energy Landscape (`.xpm`) Visualizer & 12 Colormaps**: `3D Surface`, `3D Surface with Contours`, `3D Wireframe`, `3D Tri-Surface`, `3D Contour Surface`, `3D Gradient Surface`, `3D Scatter Plot`, `2D Heatmap`, `2D Block Plot`, `2D Contour Plot`, and `2D Filled Contour`, with Gaussian smoothing ($\sigma$), 5th–95th percentile Auto-Scale, live Energy Statistics bar, `.csv`/`.txt`/`.npy` matrix export, and 300/600 DPI PNG/SVG/PDF export.
  - **3D Ramachandran Landscape Mapper**: Interactive `3D Landscape`, `2D Scatter`, and `2D Density` plots from `rama.xvg` or direct PDB dihedral calculation.
  - **SHAM & Multi-Format CV Merger**: Merge any two Collective Variable files (`.xvg`, `.csv`, `.txt`, `.dat`), run `gmx sham` dynamically on Linux or Windows, and inspect the resulting `.xpm` directly in the FEL Visualizer.
- **Multi-Tab GROMACS File & Code Editor (`gmxstudio/gui/file_editor_view.py`)**: Syntax highlighting for `.mdp`, `.top`, `.itp`, `.gro`, `.ndx`, Python, Shell/SLURM, and `.log` files with line-number and saved/unsaved/bookmark gutter markers, Find & Replace, Go to Line, Toggle Comment, Duplicate Line, Word Wrap, Font Zoom, and bracket matching.
- **Pre-Parameterized Ligand `.zip` Bundle Import (`import_ligand_bundle_zip`)**: Safe zip-slip-checked import of SwissParam / CGenFF / CHARMM-GUI / ACPYPE `.zip` archives with automatic pure-Python `.pdb` → `.gro` conversion.
- **Native Windows 10/11 Support & Fast PyInstaller Packaging**: Cross-platform Windows CPU/RAM/GPU telemetry (`hardware.py`), `gmx.exe` / Conda / MSYS2 discovery (`gromacs_env.py`), Windows managed venv (`dependency_manager.py`), PowerShell PyInstaller build script (`packaging/windows/build_windows.ps1`), Inno Setup `.exe` installer (`packaging/windows/gmxstudio.iss`), and automated GitHub Actions Windows x64 release workflow (`.github/workflows/windows_release.yml`).
### Fixed
- Converted relative imports in `gmxstudio/app.py` to absolute `gmxstudio.*` imports for reliable standalone binary execution on Linux (Nuitka) and Windows (PyInstaller).
- Pinned Linux CI workflows to `ubuntu-24.04` and removed obsolete `python3-pyqt6.qtopengl` apt dependency.

## [3.7.0] — 2026-12-21
### Added
- **Protein Aggregation, IDP & Multi-Replica Workbench** (`gmxstudio/core/aggregation.py`, `gmxstudio/gui/aggregation_view.py`): intermolecular H-bonds, inter-chain contact maps & interface hotspots, $\beta$-sheet evolution, hydrophobic SASA, intra/inter-chain salt bridges, inter-chain distance distributions, GROMOS clustering + Markov transition matrix, IDP geometry ($R_g$, $R_{ee}$, $R_{ee}/R_g$, asphericity), and multi-replica JSD convergence assessment.
- **Multi-Replica Production Launch** in Batch Pipeline (`1–10` velocity-seeded replicas with `replicas_manifest.json`).
- **Reproducible Scientific Benchmark Suite** (`benchmarks/run_benchmarks.py`, `benchmarks/README.md`) and **Scientific Source-Code Audit Guide** (`docs/SCIENTIFIC_AUDIT_GUIDE.md`).

## [3.6.0] — 2026-12-21
### Added
- Academic citation infrastructure (`CITATION.cff`, `gmxstudio/core/citation.py`, `gmxstudio --cite`, Zenodo DOI `10.5281/zenodo.25491136`).
- Ed25519 cryptographic binary signing and verification (`gmxstudio --verify`) with private-to-public Nuitka `.deb` release workflow.
- Human-readable simulation duration entry (`ps` / `ns` / `µs`) with automatic `nsteps` and stride synchronization, plus Martini 3 `-DPOSRES` macro guards.

## [3.5.0] — 2026-12-21
### Added
- Depth-buffered OpenGL 4.5 3D viewer (`QOpenGLWidget`, 4× MSAA, secondary-structure cartoons, 3D ray-sphere picking, trajectory identity checks and frame scrubbing).
- Crash/restart job reconciliation (`JobManager` persisted `jobs.json` with checkpoint resumption).
- Portable relative project artifacts (`validate_artifacts()`) and hardened SSRF / IPv6 / download-limit network protections.

## [3.4.0] — 2026-12-20
### Added
- Real AutoDock Vina / GNINA / Smina docking integration with Open Babel Gasteiger charges (zero-charge fallback disabled).
- Project Schema v2 non-destructive import, named `Route` navigation, export-only enhanced sampling & PLUMED templates, and strict `-maxwarn 0` enforcement.

## [3.3.0] — 2026-12-20
### Added
- Archive traversal/symlink extraction guards, strict water-model compatibility enforcement (no silent swaps), PDB altloc/insertion-code preservation, and official database URL allowlisting.

## [3.2.0] — 2026-12-20
### Added
- UCSF ChimeraX `.cxc` script export, automatic binding-site pocket detection, offline Martini 3 force-field bundle support, and workspace project discovery.

## [1.3.0] — 2026-12-20
### Added
- HiDPI fractional display scaling (`PassThrough` rounding policy), automatic 90%-screen fit, scrollable views, and configurable **UI Scale** selector (`Auto`, `0.85`, `1.0`, `1.15`, `1.25`, `1.5`).
- Ubuntu / GNOME launcher integration (`StartupWMClass=gmxstudio`, SVG/PNG hicolor icons, `DEBIAN/postinst` triggers).

## [1.2.1] — 2026-12-20
### Added
- Universal multi-vendor GPU support (NVIDIA CUDA, Intel SYCL/oneAPI, AMD ROCm/HIP, OpenCL) with multi-GPU `-gpu_id` binding, PME/FEP offload guards, and automatic CPU fallback.

## [1.2.0] — 2026-12-20
### Fixed
- Automatic shared-library resolution (`LD_LIBRARY_PATH`) for Intel oneAPI (`libiomp5.so`, `libsycl.so`), CUDA, ROCm, and `ldd`-detected libraries.
- Routed Martini 3 coarse-grained topology generation through `martinize2` (`vermouth`) instead of `gmx pdb2gmx`.

## [1.1.0] — 2026-12-20
### Added
- Online structure search and download (RCSB PDB, AlphaFold DB, PubChem 3D).
- Online external force-field downloader (CHARMM36m, Martini 3, AMBER14SB+OL15) and self-managed Python dependency resolver.
- Moved `gromacs` from `Depends:` to `Suggests:` in `.deb` and `.rpm` packages so existing custom GROMACS builds are never overwritten.

## [1.0.0] — 2026-12-20
### Added
- Initial release with PySide6/PyQt6 GUI, headless CLI, real GROMACS pipeline, trajectory analysis suite, and validated benchmark project.

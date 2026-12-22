## [3.7.0] - 2026-12-21
- **Added Protein Aggregation, IDP & Multi-Replica Workbench** (`gmxstudio/core/aggregation.py`, `gmxstudio/gui/aggregation_view.py`): intermolecular H-bonds, inter-chain contact maps & interface hotspots, $\beta$-sheet evolution, hydrophobic SASA, intra/inter-chain salt bridges, inter-chain distance distributions, GROMOS clustering + Markov transition matrix, IDP geometry ($R_g$, $R_{ee}$, $R_{ee}/R_g$, asphericity), and multi-replica JSD convergence assessment.
- **Added Multi-Replica Production Launch** in Batch Pipeline (`1–10` velocity-seeded replicas with `replicas_manifest.json`).
- **Added Reproducible Scientific Benchmark Suite** (`benchmarks/run_benchmarks.py`, `benchmarks/README.md`) and **Scientific Source-Code Audit Guide** (`docs/SCIENTIFIC_AUDIT_GUIDE.md`).
- **Repositioned** as an integrated computational biophysics workstation for molecular simulation, structural analysis, and reproducible research; updated GitHub Pages landing page.

# Changelog

## [1.3.0] - 2026-12-20
### Added
- HiDPI fractional display scaling (`PassThrough` rounding policy), automatic 90%-screen fit, scrollable views, and a configurable **UI Scale** selector (`Auto`, `0.85`, `1.0`, `1.15`, `1.25`, `1.5`) in Settings.
- Ubuntu / GNOME "Show Apps" launcher integration with `StartupWMClass=gmxstudio`, both scalable SVG and 256x256 PNG hicolor icons, and `DEBIAN/postinst` triggers (`update-desktop-database` and `gtk-update-icon-cache`).
- GitHub-ready repository scaffolding: `.gitignore`, `.github/workflows/ci.yml`, `CONTRIBUTING.md`, `CHANGELOG.md`, and vector/raster app icons under `assets/`.

## [1.2.1] - 2026-12-20
### Added
- Universal multi-vendor GPU support (NVIDIA CUDA, Intel SYCL/oneAPI, AMD ROCm/HIP, OpenCL) with multi-GPU `-gpu_id` binding, PME/FEP offload guards, and automatic CPU fallback.

## [1.2.0] - 2026-12-20
### Fixed
- Automatic shared-library resolution (`LD_LIBRARY_PATH`) for Intel oneAPI (`libiomp5.so`, `libsycl.so`), CUDA, ROCm, and `ldd`-detected libraries.
- Routed Martini 3 coarse-grained topology generation through `martinize2` (`vermouth`) instead of `gmx pdb2gmx`.

## [1.1.0] - 2026-12-20
### Added
- Online structure search and download (RCSB PDB, AlphaFold DB, PubChem 3D).
- Online external force-field downloader (CHARMM36m, Martini 3, AMBER14SB+OL15) and self-managed Python dependency resolver.
- Moved `gromacs` from `Depends:` to `Suggests:` in `.deb` and `.rpm` packages so existing custom GROMACS builds are never overwritten.

## [1.0.0] - 2026-12-20
### Added
- Initial release with 12-view PySide6/PyQt6 GUI, headless CLI, real GROMACS pipeline, trajectory analysis suite, and validated benchmark project.

# gmxStudio Developer Guide

## 1. Modular Architecture

```text
gmxstudio/
├── core/                  # Zero Qt dependencies; 100% unit-testable & headless-capable
│   ├── hardware.py        # Linux /proc, nvidia-smi, sycl-ls, rocminfo, clinfo detection
│   ├── gromacs_env.py     # gmx/gmx_mpi discovery, version flags, .ff scanning, plugins
│   ├── structure.py       # PDB/GRO/mmCIF/MOL2/SDF parsers, diagnostics, pH protonation
│   ├── forcefields.py     # Force-field catalog, compatibility validator, .top/.itp parser
│   ├── mdp_generator.py   # Validated MDP presets, SMD/FEP/PLUMED generators, validator
│   ├── project.py         # Directory tree, SHA-256 provenance, .tar.gz export/import
│   ├── pipeline.py        # Subprocess GROMACS runner, md.log parser, checkpointing, SLURM
│   └── analysis.py        # XVG parser, gmx analysis wrappers, DCCM, 300-DPI Matplotlib
├── gui/                   # PySide6 (PyQt6 fallback) desktop layer
│   ├── qt_compat.py       # Unified Qt6 imports & dark/light scientific QSS
│   ├── mol_viewer.py      # Interactive 3D molecular structure viewer + ChimeraX bridge
│   ├── views_setup.py     # Views 1–6 (Dashboard through Simulation Parameters)
│   ├── views_runtime.py   # Views 7–12 (Advanced through Settings)
│   └── main_window.py     # Main window shell & QThread async execution
├── app.py                 # GUI entrypoint (gmxstudio)
└── cli.py                 # Headless CLI entrypoint (gmxstudio-cli)
```

## 2. Design Principles

- **Engine Independence**: Nothing in `gmxstudio/core/` imports Qt. Future computational backends (e.g., OpenMM, AMBER `pmemd`, or remote REST/SSH execution daemons) can implement the same stage interface without touching GUI views.
- **Non-Blocking UI**: All `GromacsEngine` subprocess calls run inside `BackgroundWorker(QThread)` in `main_window.py`, streaming logs to `SimulationMonitorView` via Qt signals.
- **Version Compatibility Handling**: `GromacsInstallation` exposes explicit capability properties (`supports_c_rescale`, `supports_gpu_update`, `uses_new_dssp`). For example, `TrajectoryAnalyzer.compute_msd()` handles the upstream GROMACS 2022.x `St12length_error` bug on sub-picosecond trajectory strides by falling back to `gmx trjconv -pbc nojump` + exact NumPy Einstein MSD calculation.

## 3. Extending gmxStudio

- **Adding a Force Field**: Append a `ForceFieldSpec` entry to `FORCE_FIELD_CATALOG` in `core/forcefields.py` specifying `family`, `resolution`, `compatible_water`, `rcoulomb_nm`, `rvdw_nm`, `vdw_modifier`, and `reference`.
- **Adding an Analysis Metric**: Add a method to `TrajectoryAnalyzer` in `core/analysis.py` that calls `self.engine.run_gmx(...)`, parses `.xvg` with `parse_xvg()`, and register a button in `TrajectoryAnalysisView` (`gui/views_runtime.py`).

## 4. Linux Packaging

- **Debian / Ubuntu (`.deb`)**: `./packaging/deb/build_deb.sh dist/`
- **Fedora / RHEL (`.rpm`)**: `rpmbuild -ba packaging/rpm/gmxstudio.spec`
- **Portable AppImage**: `./packaging/appimage/build_appimage.sh`
- **Flatpak**: `flatpak-builder build-dir packaging/flatpak/org.gmxstudio.gmxStudio.yml`

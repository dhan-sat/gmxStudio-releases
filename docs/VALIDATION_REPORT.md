# gmxStudio 3.9.0 — Test & Validation Report

**Date:** 22 December 2026  
**Host Environment:** Ubuntu 24.04 LTS / Debian GNU/Linux 12, Python 3.11–3.12, x86_64

## 1. Verified Installed Backends
- **GROMACS**: `2022–2026` (`/usr/bin/gmx`, `/usr/bin/gmx_mpi`, Conda/MSYS2 `gmx.exe` on Windows)
- **AutoDock Vina**: `v1.2.3` (`/usr/bin/vina`)
- **Open Babel**: `3.1.1` (`/usr/bin/obabel`)
- **OpenGL / Display**: PyOpenGL `3.1.x`, `PySide6.QtOpenGLWidgets` / `PyQt6.QtOpenGLWidgets`, Mesa OpenGL 4.5 (`llvmpipe`), `xvfb`
- **Python Scientific Stack**: NumPy, SciPy, Matplotlib, psutil, FFmpeg

## 2. Automated Test Suite (Live X11 / Mesa OpenGL 4.5)
Command executed:
```bash
PYTHONPATH=. xvfb-run -a -s "-screen 0 1280x900x24" python3 -m unittest discover -s tests -v
```
**Result:** **67 / 67 PASSED** (0 failures, 0 errors, 0 skipped).

Key verified test suites:
- `tests/test_gmxstudio.py`: Real GROMACS Ala10 integration smoke workflow (`pdb2gmx → solvate → EM → NVT → NPT → MD`), hardware/GPU flag detection, MDP validation, project lifecycle.
- `tests/test_v320_features.py`: ChimeraX `.cxc` script generation, binding-site detection, Martini 3 offline bundle, project discovery.
- `tests/test_v330_audit_and_suite.py`: Archive traversal/symlink guards, strict water model (no silent swap), altloc/icode preservation, URL allowlist, sequence & enhanced-sampling checks.
- `tests/test_v340_real_backends.py`: Real AutoDock Vina + Open Babel docking with non-zero Gasteiger charges, zero-charge fallback disabled, SSRF/archive hardening, Schema v2 non-destructive import, export-only enhanced sampling & PLUMED validation, IUPAC validation, named `Route` navigation, `gmx grompp -maxwarn 0`.
- `tests/test_v350_audit_fixes.py`: Live X11/Mesa OpenGL 4.5 rendering & depth-aware 3D ray-sphere picking, trajectory identity & frame scrubbing, job crash/restart reconciliation, IPv6/SSRF/download-limit security hardening, portable project artifacts.
- `tests/test_v360_citation_and_release.py`: `CITATION.cff` & Zenodo metadata validation, citation CLI flags, Ed25519 binary signing/tamper detection, GitHub Actions & Nuitka build scripts, `ps`/`ns`/`µs` duration-to-steps sync, topology `-DPOSRES` macro guards.
- `tests/test_v370_aggregation_and_benchmarks.py`: Protein aggregation & IDP ensemble workbench, reproducible scientific benchmark runner & redocking RMSD harness, multi-replica GUI & convergence checks.
- `tests/test_v380_studio_and_windows.py`: All 11 FEL `.xpm` visualization modes + statistics + `.csv`/`.txt`/`.npy` export, all 8 metric-specific 4-panel Graphical Dynamics multi-plots, 3D Ramachandran landscape mapper, SHAM multi-format CV merger, Multi-Tab GROMACS File Editor, top horizontal stage tab strip & side-by-side console split, pre-parameterized ligand `.zip` bundle import, and Windows cross-platform guards.

## 3. Packaging & Release Verification
- **Linux Standalone Binary (`gmxstudio_3.9.0_amd64.deb`)**: Built via Nuitka `--standalone` on Ubuntu 24.04 (`Private Source -> Public Binary Release`), Ed25519-signed, and verified with `gmxstudio --version` and `gmxstudio --verify`.
- **Windows x64 Standalone (`gmxStudio-3.9.0-win64-setup.exe` & `gmxStudio-3.9.0-win64-portable.zip`)**: Built via PyInstaller `--onedir --windowed` and Inno Setup 6 (`Windows x64 Standalone Binary Release (PyInstaller)`) with `SHA256SUMS-win64.txt`.
- **RPM / AppImage / Flatpak**: Spec/manifest templates maintained at `3.9.0` (marked Experimental / Community-built).

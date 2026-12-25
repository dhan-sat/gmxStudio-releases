# gmxStudio 3.9.0 — Test & Validation Report

**Date:** 24 December 2026  
**Host Environment:** Ubuntu 24.04 LTS / Debian GNU/Linux 12 (with RPM 4.18 validation), Python 3.11–3.12, x86_64

## 1. Verified Installed Backends
- **GROMACS**: `2022–2026` (`/usr/bin/gmx`, `/usr/bin/gmx_mpi`, Conda/MSYS2 `gmx.exe` on Windows)
- **AutoDock Vina**: `v1.2.3–1.2.5` (`/usr/bin/vina` / direct Windows x64 auto-installer)
- **Open Babel**: `3.1.1` (`/usr/bin/obabel` / managed `micromamba` fallback)
- **OpenGL / Display**: PyOpenGL `3.1.x`, `PySide6.QtOpenGLWidgets` / `PyQt6.QtOpenGLWidgets`, Mesa OpenGL 4.5 (`llvmpipe`), `xvfb`
- **Python Scientific Stack**: NumPy, SciPy, Matplotlib, cryptography, psutil, FFmpeg

## 2. Automated Test Suite (Live X11 / Mesa OpenGL 4.5 + RPM End-to-End)
Command executed:
```bash
PYTHONPATH=. xvfb-run -a -s "-screen 0 1280x900x24" python3 -m unittest discover -s tests -v
```
**Result:** **114 / 114 PASSED** (0 failures, 0 errors, 0 skipped; `39.108s`, benchmark suite `all_passed=True`).

Key verified test suites:
- `tests/test_gmxstudio.py`: Real GROMACS Ala10 integration smoke workflow (`pdb2gmx -> solvate -> EM -> NVT -> NPT -> MD`), hardware/GPU flag detection, MDP validation, project lifecycle.
- `tests/test_v320_features.py`: ChimeraX `.cxc` script generation, binding-site detection, Martini 3 offline bundle, project discovery.
- `tests/test_v330_audit_and_suite.py`: Archive traversal/symlink guards, strict water model (no silent swap), altloc/icode preservation, URL allowlist, sequence & enhanced-sampling checks.
- `tests/test_v340_real_backends.py`: Real AutoDock Vina + Open Babel docking with non-zero Gasteiger charges, zero-charge fallback disabled, SSRF/archive hardening, Schema v2 non-destructive import, export-only enhanced sampling & PLUMED validation, IUPAC validation, named `Route` navigation, `gmx grompp -maxwarn 0`.
- `tests/test_v350_audit_fixes.py`: Live X11/Mesa OpenGL 4.5 rendering & depth-aware 3D ray-sphere picking, trajectory identity & frame scrubbing, job crash/restart reconciliation, IPv6/SSRF/download-limit security hardening, portable project artifacts.
- `tests/test_v360_citation_and_release.py`: `CITATION.cff` & Zenodo metadata validation, citation CLI flags, Ed25519 binary signing/tamper detection, GitHub Actions & Nuitka build scripts, `ps`/`ns`/`µs` duration-to-steps sync, topology `-DPOSRES` macro guards.
- `tests/test_v370_aggregation_and_benchmarks.py`: Protein aggregation & IDP ensemble workbench, reproducible scientific benchmark runner & redocking RMSD harness, multi-replica GUI & convergence checks.
- `tests/test_v380_studio_and_windows.py`: All 11 FEL `.xpm` visualization modes + statistics + `.csv`/`.txt`/`.npy` export, all 8 metric-specific 4-panel Graphical Dynamics multi-plots, 3D Ramachandran landscape mapper, SHAM multi-format CV merger, Multi-Tab GROMACS File Editor, top horizontal stage tab strip & side-by-side console split, pre-parameterized ligand `.zip` bundle import, and Windows cross-platform guards.
- `tests/test_v390_scientific_and_workflows.py`: Shared typed contracts, live `CapabilityRegistry`, Schema v3 reversible migration & SHA-256 verification, symmetry-aware Hungarian RMSD, WHAM contiguous block bootstrap, experimental CSV/TSV comparison, and topological `WorkflowDAG` crash/resume recovery.
- `tests/test_v390_ui_redesign_and_windows.py`: Native `QDockWidget` dynamic workspace across all 18 modules (float, snap, split, tabify, resize, off-screen monitor clamping, layout persistence), wired `Advanced & HPC` enhanced sampling protocols (`[Template / Export-Only]`), Windows multi-resolution `.ico` wiring, and 1-click cross-platform auto-installer routing.
- `tests/test_rpm_packaging.py`: End-to-end CentOS/RHEL/Rocky/AlmaLinux/Fedora `.rpm` build (`packaging/rpm/build_rpm.sh`), `rpm -K --nosignature`, `desktop-file-validate`, `rpm2cpio | cpio` extraction, `gmxstudio` import & `gmxstudio.cli capabilities` smoke test, and `dnf`/`yum` + `micromamba` fallback verification.

## 3. Packaging & Release Verification
- **Debian / Ubuntu (`.deb`)**: `gmxstudio_3.9.0_all.deb` built via `packaging/deb/build_deb.sh` and verified with `dpkg-deb --info` and `sha256sum -c SHA256SUMS.txt`.
- **CentOS / RHEL / Rocky Linux / AlmaLinux / Fedora (`.rpm`)**: `gmxstudio-3.9.0-1.noarch.rpm` built via `packaging/rpm/build_rpm.sh` using Python-version-neutral `/usr/share/gmxstudio` and weak `Recommends:` dependencies; verified with `rpm -K --nosignature`, `desktop-file-validate`, `rpm2cpio | cpio`, and live CLI smoke test.
- **Windows x64 (`gmxStudio-3.9.0-win64-setup.exe` & `gmxStudio-3.9.0-win64-portable.zip`)**: Built via PyInstaller `--onedir --windowed` and Inno Setup 6 (`Windows x64 Standalone Binary Release`) with 7-resolution `gmxstudio.ico`, `AppUserModelID`, and `SHA256SUMS-win64.txt`.
- **AppImage / Flatpak**: Build templates maintained at `3.9.0`.

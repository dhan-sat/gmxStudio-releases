# gmxStudio

**Linux Desktop Molecular Dynamics, Docking & 3D Visualization Workstation**

[![License: Proprietary Academic](https://img.shields.io/badge/License-Proprietary%20(Free%20for%20Academic)-1D4ED8.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-3776AB.svg)](pyproject.toml)
[![Platform: Linux](https://img.shields.io/badge/Platform-Ubuntu%20%7C%20Debian%20Linux-E95420.svg)](packaging/deb/build_deb.sh)
[![Version](https://img.shields.io/badge/Version-3.6.0-0D9488.svg)](CHANGELOG.md)

**gmxStudio** is an open-source Linux desktop workstation (`PyQt6` / `PyOpenGL`) that orchestrates **GROMACS** molecular dynamics, **AutoDock Vina** / **Open Babel** molecular docking, depth-buffered **OpenGL 3D molecular visualization**, and reproducible trajectory analysis with durable job tracking and academic citation support.

## Key Capabilities

- **GROMACS MD Workflow**: Structured project workspace (`project.json` Schema v2 with portable relative artifact paths and SHA-256 checksums), `pdb2gmx` with strict water-model enforcement (no silent swaps), solvation, ion neutralization, EM, NVT, NPT, and Production MD (`maxwarn=0`).
- **Depth-Buffered OpenGL 3D Viewer**: Live `QOpenGLWidget` + PyOpenGL viewport (24-bit depth, 4x MSAA, Display-List batching), secondary-structure-aware 3D protein cartoons (α-helix ribbons, β-sheet strands with directional arrowheads, coil tubes), translucent VdW/SAS envelope, depth-aware 3D ray-sphere atom picking + 2-atom distance (Å), solvent/ion toggle, and identity-validated trajectory scrubbing (native multi-frame `.pdb`/`.gro` + optional `MDAnalysis` `.xtc`/`.trr`) with Center Solute and Kabsch Backbone Alignment.
- **Molecular Docking**: AutoDock Vina + Open Babel Gasteiger charge preparation (no zero-charge fallback), multi-molecule SDF splitting, empirical score reporting in `kcal/mol` (never fabricated `Ki/Kd`), and explicit ACPYPE requirement check before complex MD handoff.
- **Security & Reliability**: Pinned-DNS HTTPS opener (mitigates DNS-rebinding TOCTOU), official scientific host allowlist, IPv4/IPv6 anti-SSRF protection, streaming download caps, staged traversal/symlink-safe archive extraction, and crash-resilient `JobManager` (`jobs.json`) with dead-PID reconciliation.
- **Built-In Academic Citation**: `CITATION.cff`, `.zenodo.json`, `Help → Cite gmxStudio (BibTeX / APA)...`, and `gmxstudio --cite`.

See [`docs/CAPABILITY_MATRIX.md`](docs/CAPABILITY_MATRIX.md) and [`docs/VALIDATION_REPORT.md`](docs/VALIDATION_REPORT.md) for strict evidence-tiered verification status (Unit Tested, Backend Smoke Tested, Live X11/Mesa Visual Verified, and Experimental/Unverified items).

## Quick Install (Ubuntu / Debian)

Download the latest `.deb` from the [GitHub Releases](../../releases) page and install:

```bash
sudo apt-get update
sudo apt-get install -y ./gmxstudio_3.6.0_all.deb
gmxstudio --version
gmxstudio
```

Verify package integrity with `SHA256SUMS.txt` from the release page:
```bash
sha256sum -c SHA256SUMS.txt
```

## Development & Running Tests

```bash
sudo apt-get install -y gromacs autodock-vina openbabel python3-pyqt6 python3-pyqt6.qtopengl python3-opengl python3-numpy python3-scipy python3-matplotlib xvfb libgl1-mesa-dri
PYTHONPATH=. xvfb-run -a -s "-screen 0 1280x900x24" python3 -m unittest discover -s tests -v
```

## Academic Citation

Click **Cite this repository** in the GitHub sidebar (powered by [`CITATION.cff`](CITATION.cff)), run `gmxstudio --cite`, or use **Help → Cite gmxStudio** inside the app:

```bibtex
@software{sateesh_2026_gmxstudio,
  author       = {Dhananjay Sateesh},
  title        = {gmxStudio: Linux Desktop Molecular Dynamics, Docking & 3D Visualization Workstation},
  version      = {3.6.0},
  year         = {2026},
  publisher    = {GitHub / Zenodo},
  license      = {GPL-3.0-or-later}
}
```

When publishing results generated with gmxStudio, please also cite the underlying scientific engines used (GROMACS, AutoDock Vina, Open Babel, and UCSF ChimeraX if applicable).

## License

Copyright © 2026 **Dhananjay Sateesh**. Licensed under **Proprietary — Free for Academic & Non-Commercial Research Only** (Commercial license required for industry/for-profit use). Dynamically links to PySide6 (`LGPL-3.0`); see [`THIRD_PARTY_NOTICES.txt`](THIRD_PARTY_NOTICES.txt). See [`LICENSE`](LICENSE).

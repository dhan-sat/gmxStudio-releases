# gmxStudio 3.8.0 — Evidence-Tiered Capability Matrix

Every capability below is classified strictly by its **verified evidence tier** — never conflating a unit test or short smoke test with a scientific benchmark or multi-distro release.

**Evidence Tiers:**
- **Tier 1 — Unit Tested**: Pure logic, parsers, security validators, and state machines verified by automated tests.
- **Tier 2 — Backend Smoke Tested**: External scientific binary (`gmx`, `vina`, `obabel`) invoked end-to-end on small test systems (NOT a broad scientific accuracy benchmark).
- **Tier 3 — Live X11/Mesa Visual Verified**: Rendered live on an X11 (`xcb`) + Mesa OpenGL 4.5 (`llvmpipe`) framebuffer under `xvfb-run` with framebuffer pixel & visual screenshot audit.
- **Tier 4 — Scientifically Benchmarked**: Reproducible accuracy benchmark against published reference data (e.g., redocking RMSD, decoy enrichment, long-timescale MD convergence).
- **Experimental / Unverified**: Source code or packaging recipe exists, but required external tools or target OS distributions were unavailable in the build/test environment.

| Capability | Status / Evidence Tier | Backend / Engine | Known Limitations & Honest Scope |
| :--- | :--- | :--- | :--- |
| **GROMACS All-Atom MD Pipeline** (pdb2gmx, solvate, genion, EM, NVT, NPT, Production) | **Tier 2 — Backend Smoke Tested** | GROMACS `2022.5-Debian` | Verified via 3 ps Ala10 integration smoke test (`maxwarn=0`). Not a long-timescale convergence benchmark. |
| **3D Molecular Viewer — OpenGL Viewport** (Cartoon helices/sheets/arrows, Sticks, Ball & Stick, Spacefill, Translucent VdW/SAS Envelope, Picking, Z-Slab) | **Tier 3 — Live X11/Mesa Visual Verified** | `QOpenGLWidget` + PyOpenGL `3.1.6` (Display-List Batched, 24-bit Depth, 4x MSAA) | Live-verified on X11/Mesa OpenGL 4.5 (`llvmpipe`, ~0.8 ms cached redraw). Translucent VdW/SAS envelope is a probe-inflated shell, not a triangulated Connolly/SES mesh. Hardware NVIDIA/AMD/Intel Wayland rendering not yet tested in this VM. |
| **Trajectory Playback & Scrubbing** (Multi-frame `.pdb`/`.gro` native; `.xtc`/`.trr` via MDAnalysis) | **Tier 1 & Tier 3 — Identity-Validated & Scrub-Tested** | Native PDB/GRO parser + optional `MDAnalysis` | Enforces 1-to-1 `(resname, atom_name)` identity match; provides explicit Center Solute & Kabsch Backbone Alignment toggles. Binary `.xtc`/`.trr` requires `MDAnalysis` (absent in VM). Wrapped PBC trajectories still require `gmx trjconv -pbc mol/whole`. |
| **Molecular Docking & Multi-SDF Screening** | **Tier 2 — Backend Smoke Tested** | AutoDock Vina `1.2.3` + Open Babel `3.1.1` | Requires real Open Babel Gasteiger charges (zero-charge fallback removed). Reports empirical Vina score (`kcal/mol`) only — never `Est. Ki`. **Not Tier 4**: no redocking RMSD or decoy enrichment benchmark yet. |
| **Docking → GROMACS MD Complex Handoff** | **Blocked / Unverified (Requires ACPYPE)** | `acpype` (GAFF2) + GROMACS | Explicitly blocked in UI and code when `acpype` is absent; never silently drops the ligand. End-to-end protein-ligand complex parameterization & minimization remains unverified until `acpype` is installed. |
| **Optional UCSF ChimeraX Ray-Tracing & MP4 Export** | **Tier 1 — Script & Quoting Unit Tested** | External `chimerax` | `.cxc` script generation and safe path quoting verified; live ChimeraX execution unverified (`chimerax` absent in VM). |
| **Enhanced Sampling** (REMD, Umbrella, SMD, Metadynamics/PLUMED) | **Template / Export-Only (Tier 1)** | GROMACS / `gmx_mpi` / PLUMED | Explicitly tagged `export_only` in core & UI; generates validated MDP/PLUMED templates only. Not end-to-end executed. |
| **Sequence Alignment, Mutation Template & Quality/QSAR** | **Tier 1 — Unit Tested (Heuristic)** | Built-in Python (background `QThread`) | Alignment discloses non-BLOSUM62 custom scoring; mutation is labeled `Backbone Mutation Template (Requires Side-Chain Rebuild & EM)`; PROPKA3/RDKit/Biopython optional backends absent in VM. |
| **Durable Job Tracking & Crash Recovery** | **Tier 1 — Unit Tested** | `JobManager` (`jobs.json`) | Persists PID, PGID, argv, inputs/outputs, TPR/checkpoint paths; reconciles stale dead-PID `running` jobs to `interrupted` on startup. |
| **Security (HTTPS Allowlist, Pinned-DNS Anti-SSRF, Safe Archives)** | **Tier 1 — Unit Tested** | `security.py` (`_PinnedHTTPSConnection`) | Blocks HTTP, non-allowlisted hosts, direct IPv4/IPv6, IPv4-mapped IPv6, userinfo, non-443 ports, size-cap overflows, traversal, symlinks, and duplicate archive entries. |
| **Project Schema v2 & Portable Artifacts** | **Tier 1 — Unit Tested** | `project.py` | Atomic writes, non-destructive `import_archive()`, relative artifact paths surviving move/rename, `validate_artifacts()`. |
| **Debian `.deb` Packaging** | **Verified on Debian 12 (bookworm)** | `dpkg-deb` / `apt-get` | Built `gmxstudio_3.8.0_amd64.deb` and clean-installed on Debian 12. |
| **RPM / AppImage / Flatpak Packaging** | **Experimental / Unverified** | `packaging/{rpm,appimage,flatpak}` | Versioned recipes included, but NOT built or clean-install tested on Fedora/Arch/Flatpak. |

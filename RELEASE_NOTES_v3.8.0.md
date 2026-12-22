# gmxStudio v3.8.0 — Release Notes

**Title**: gmxStudio: An Integrated Software Suite for Molecular Dynamics, Docking, and Structural Analysis  
**Author**: Dhananjay Sateesh  
**DOI**: https://doi.org/10.5281/zenodo.25491136  
**Platforms**: Ubuntu / Debian Linux (`amd64` signed `.deb`) & Windows 10/11 (`win64` installer `.exe` & portable `.zip`)

## Highlights

### 1. Unified Desktop Interface & High-Contrast 3D Molecular Viewer
- **Top Horizontal Stage Tab Strip & Side-by-Side Console**: Scrollable top stage tab bar with an active accent indicator across all 18 workflow stages, paired with a default **Side-by-Side Form Controls | Live GROMACS Execution Console** split (one-click switchable to Bottom Panel or collapsible, plus optional collapsible Left Sidebar).
- **High-Contrast OpenGL 3D Molecular Viewer**: Jet-black scientific OpenGL canvas with vibrant secondary-structure cartoon ribbons (magenta α-helices, gold β-sheet strands with arrowheads, silver coils), glossy `Na+` / `Cl-` ion spheres, ball-and-stick ligands, and an integrated left **Workspace Hierarchy Tree & Object / Ligand Inspector**.
- **Live Status Header on Dashboard**: Real-time digital clock/date pill, live CPU / RAM / Disk utilization badges, and expanded module quick-launch grid.

### 2. Graphical Dynamics, 11-Mode FEL Visualizer & 3D Ramachandran Studio
- **8 Metric-Specific 4-Panel Graphical Dynamics Dashboards**: Dedicated `.xvg` cards for **Hydrogen Bonds**, **Ramachandran**, **PCA Eigenvalues**, **PCA Projection**, **RMSD Trajectory**, **RMSF Analysis**, **Gyrate**, and **SASA** — each supporting **Browse**, interactive **Single Plot**, and tailored **4-Panel Statistical Multi-Plot** dashboards (e.g., RMSD derivative & convergence, H-bond running average & boxplot, PCA cumulative variance & log scree, Gyrate compactness & running mean ± 1σ, SASA relative exposure % & |ΔSASA|, and 4-panel Ramachandran density/histograms).
- **11-Mode Free Energy Landscape (`.xpm`) Visualizer & 12 Colormaps**: Load any GROMACS `.xpm` free energy matrix (`gmx sham`) and switch live across all 11 representations: `3D Surface`, `3D Surface with Contours`, `3D Wireframe`, `3D Tri-Surface`, `3D Contour Surface`, `3D Gradient Surface`, `3D Scatter Plot`, `2D Heatmap`, `2D Block Plot`, `2D Contour Plot`, and `2D Filled Contour`. Includes custom `GROMACS Enhanced` and `Energy Landscape` colormaps, range-preserving Gaussian smoothing ($\sigma$), 5th–95th percentile Auto-Scale, live Energy Statistics bar, `.csv`/`.txt`/`.npy` matrix export, and 300/600 DPI PNG/SVG/PDF export.
- **3D Ramachandran Landscape Mapper**: Load `rama.xvg` or compute $(\phi, \psi)$ dihedrals directly from a `.pdb` file, toggling live between `3D Landscape` (3D density peak + projected Glycine/Proline/Other scatter), `2D Scatter`, and `2D Density`.
- **SHAM & Multi-Format CV Merger**: Merge the 2nd column of any two Collective Variable files (`.xvg`, NAMD `.csv`/`.txt`, or whitespace `.dat`) into a `gmx sham`-ready `.xvg`, execute `gmx sham` dynamically via detected GROMACS on Linux or Windows, and open the resulting `.xpm` directly in the FEL Visualizer.

### 3. Multi-Tab GROMACS File & Code Editor
- Native multi-tab editor for `.mdp`, `.top`, `.itp`, `.gro`, `.ndx`, Python, Shell/SLURM, and `.log` files with syntax highlighting, line numbers + unsaved/saved/bookmark gutter markers, Find & Replace, Go to Line, Toggle Comment, Duplicate Line, Word Wrap, Font Zoom, and bracket matching.

### 4. Pre-Parameterized Ligand `.zip` Bundle Import
- Import pre-parameterized ligand archives (`.zip` from SwissParam, CGenFF, CHARMM-GUI, or ACPYPE) directly in **Structure & Ligands**.
- Automatically validates archive safety (zip-slip protection), extracts `.itp` + optional `posre*.itp`, reads `[ moleculetype ]` dynamically, converts `.pdb` → `.gro` in pure Python when `.gro` is absent, and wires the ligand straight into `topol.top`.

### 5. Native Windows 10/11 Support & Fast PyInstaller Releases
- Full cross-platform compatibility across hardware telemetry (`hardware.py`), GROMACS executable & Conda/MSYS2 discovery (`gromacs_env.py`), and managed Python virtual environments (`dependency_manager.py`).
- Automated Windows x64 standalone builds powered by **PyInstaller** (`packaging/windows/build_windows.ps1`) and **Inno Setup 6** (`packaging/windows/gmxstudio.iss`), publishing both `gmxStudio-3.8.0-win64-setup.exe` and `gmxStudio-3.8.0-win64-portable.zip` with `SHA256SUMS-win64.txt`.

## Verification
- **Automated Test Suite**: `67 / 67 PASSED` under live X11 / Mesa OpenGL 4.5 (`xvfb-run`).
- **Linux Binary**: Ed25519-signed standalone Nuitka `.deb` (`gmxstudio_3.8.0_amd64.deb`).
- **Windows Binaries**: Standalone PyInstaller `.exe` installer and portable `.zip` with SHA-256 checksums.

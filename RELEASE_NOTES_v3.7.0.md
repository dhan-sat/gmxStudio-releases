# gmxStudio v3.7.0 Release Notes

**Release Date:** 2026-12-21  
**Official Zenodo DOI:** [`https://doi.org/10.5281/zenodo.25491136`](https://doi.org/10.5281/zenodo.25491136)  
**Positioning:** *An integrated computational biophysics workstation for molecular simulation, structural analysis, and reproducible research.*

## What's New in v3.7.0

### 1. Protein Aggregation, IDP Ensemble & Multi-Replica Workbench
New dedicated core engine (`gmxstudio/core/aggregation.py`) and GUI workstation tab (**Aggregation & IDP**) covering:
- **Intermolecular Hydrogen Bonds**: Per-chain pair contact dynamics (`interchain_hbonds.csv` + plot).
- **Protein–Protein Contact Map & Interface Hotspots**: Per-residue inter-chain contact frequency heatmap and ranked aggregation-interface residues (`aggregation_interface_hotspots.csv`).
- **Secondary-Structure & β-Sheet Evolution**: Frame-by-frame α-helix, β-sheet, turn, and coil percentages plus $\Delta\beta$-sheet tracking.
- **Hydrophobic Exposure & SASA**: Shrake–Rupley total vs. hydrophobic SASA and hydrophobic exposure fraction.
- **Salt-Bridge Dynamics**: Dynamic discovery and occupancy of intra- and inter-chain `ASP/GLU ↔ LYS/ARG/HIS` salt bridges.
- **Inter-Chain Distance Distributions**: Minimum heavy-atom and center-of-mass distance distributions with bound-state fraction.
- **GROMOS Clustering & State Transitions**: Kabsch-aligned GROMOS clustering plus Markov conformational state-transition probability matrix.
- **IDP Ensemble Geometry**: Radius of gyration ($R_g$), end-to-end distance ($R_{ee}$), Flory ratio ($R_{ee}/R_g$), and normalized asphericity $\Delta$.
- **Multi-Replica Convergence Assessment**: Pooled mean/SEM, split-half block-averaging drift, and pairwise Jensen–Shannon divergence (JSD) across independent replicas.

### 2. Multi-Replica Batch Production Launch
- Added a **Production Replicas** (`1–10`) control to the Autonomous Batch Pipeline, generating velocity-reinitialized independent replicas (`07_prod/replica_01..N`) and `replicas_manifest.json`.

### 3. Reproducible Scientific Benchmark Suite & Source-Code Audit Guide
- Added `benchmarks/run_benchmarks.py` and `benchmarks/README.md` covering all-atom MDP equivalence, Martini 3 folded vs. IDP verification, protein–ligand heavy-atom redocking RMSD ($\le 2.0\text{ \AA}$), and hardware auto-tuning crossover auditing (explicitly documenting the 3,000-atom threshold as a configurable empirical heuristic).
- Added `docs/SCIENTIFIC_AUDIT_GUIDE.md` mapping every core scientific module for peer review and source-code auditing.

### 4. Startup Backend Installer & Nuitka Packaging Fixes (Included)
- Resolved Nuitka `--standalone` Python lookup (`resolve_system_python()`), live line-by-line streaming for `pkexec apt-get` and `pip`, and always-clickable System Backend / Python Venv installer buttons.

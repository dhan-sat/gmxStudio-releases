# gmxStudio v3.7.0 — Scientific & Engineering Source-Code Audit Guide

This guide maps the core scientific modules of **gmxStudio** so reviewers, collaborators, and mentors can directly inspect simulation parameter generation, topology handling, GPU execution, docking preparation, and trajectory mathematics.

## 1. Core Scientific Modules to Audit

| Domain | Source File(s) | Key Functions / Classes |
| :--- | :--- | :--- |
| **MDP Generation & Scientific Validation** | `gmxstudio/core/mdp_generator.py` | `preset_em_params`, `preset_nvt_params`, `preset_npt_params`, `preset_production_params`, `validate_mdp_params`, `duration_to_steps` |
| **MD Pipeline & Martini 3 Topology** | `gmxstudio/core/pipeline.py` | `GromacsEngine.generate_topology`, `_infer_pdb_secondary_structure`, `run_md_stage`, `continue_production_from_checkpoint`, `_topology_has_virtual_sites` |
| **GPU / XPU Execution & Heuristics** | `gmxstudio/core/hardware.py` | `detect_hardware`, `count_gro_atoms`, `compute_optimal_mdrun_flags`, `generate_slurm_script` |
| **Standard Trajectory Analysis & PBC** | `gmxstudio/core/analysis.py`<br>`gmxstudio/core/analysis_catalog.py` | `parse_xvg`, `pbc_align` (3-stage `whole -> nojump -> mol -center -> rot+trans`), dynamic `gmx make_ndx` Martini 3 `BB` resolution |
| **Aggregation, IDP & Multi-Replica** | `gmxstudio/core/aggregation.py` | `analyze_interchain_hbonds`, `analyze_contact_map_and_interface`, `analyze_secondary_structure_evolution`, `analyze_hydrophobic_sasa`, `analyze_salt_bridges`, `analyze_interchain_distances`, `analyze_clusters_and_transitions`, `analyze_idp_ensemble`, `analyze_replica_convergence` |
| **Molecular Docking & Charge Prep** | `gmxstudio/core/docking.py` | Open Babel Gasteiger charge assignment (no zero-charge fallback), AutoDock Vina / GNINA / Smina execution, empirical `kcal/mol` reporting |
| **Provenance, Security & Signing** | `gmxstudio/core/project.py`<br>`gmxstudio/core/integrity.py`<br>`gmxstudio/core/security.py` | Schema v2 relative-path `project.json`, SHA-256 verification, Ed25519 signature checks, anti-SSRF pinned-DNS HTTPS fetching |

## 2. Explicit Scope & Validation Boundaries

- **Verified by automated tests:** MDP parameter generation/validation, Martini 3 Ramachandran $\phi/\psi$ fallback, ElNeDyn toggle & `C-rescale` barostat, 3-tier GPU step-down & virtual-site `-update cpu`, 3-stage PBC unwrapping, dynamic index resolution, all 9 Aggregation/IDP/Multi-Replica algorithms, OpenGL rendering/picking, and Nuitka-safe dependency installers.
- **Export-only (not yet integrated live runners):** Umbrella Sampling, Steered MD, REMD, FEP/TI, and PLUMED metadynamics generate validated templates and submission scripts rather than managing interactive multi-window cluster orchestration.
- **Configurable heuristic:** The Auto Mode `3,000`-atom CPU/GPU crossover threshold is an empirical starting heuristic adjustable in **Settings** (`500–50,000` atoms) to match each workstation's GPU architecture and PME workload.

## 3. Running Tests & Benchmarks Locally

```bash
# Full automated unit + GUI test suite (headless Linux)
PYTHONPATH=. xvfb-run -a -s "-screen 0 1280x900x24" python3 -m unittest discover -s tests -v

# Reproducible scientific benchmark suite
PYTHONPATH=. python3 benchmarks/run_benchmarks.py --suite all --outdir benchmarks/results
```

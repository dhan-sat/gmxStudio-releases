# gmxStudio Reproducible Scientific Benchmark Suite (v3.7.0)

This directory separates **software integration verification** (the automated `unittest` suite in `tests/`) from **scientific protocol & computational validation**.

## Quick Run

```bash
PYTHONPATH=. python3 benchmarks/run_benchmarks.py --suite all --outdir benchmarks/results
```

## Benchmark Protocols

1. **All-Atom CLI Equivalence (`--suite equivalence`)**
   - Verifies that gmxStudio's generated `em`, `nvt`, `npt`, and `production` MDP presets satisfy strict GROMACS scientific parameter validation (`-maxwarn 0`, thermostat/barostat coupling, PME cutoffs, LINCS constraints).
   - *Full production protocol:* Run a canonical globular protein (e.g., Ubiquitin `1UBQ`, `amber99sb-ildn` + TIP3P, 10–50 ns) via both gmxStudio and manual CLI GROMACS and compare `gmx energy` (potential energy, temperature, pressure, density), backbone RMSD, $R_g$, and RMSF.

2. **Martini 3 Folded vs. IDP Validation (`--suite martini3`)**
   - Verifies pure-Python Ramachandran $\phi/\psi$ secondary-structure inference when `mkdssp` is unavailable, configurable ElNeDyn elastic network defaults (`-elastic -ef 500 -el 0.5 -eu 0.9`) vs. IDP unrestrained mode, `C-rescale` pressure coupling, and Martini 3 virtual-site GPU execution (`-nb gpu -bonded gpu -update cpu`).

3. **Protein–Ligand Redocking RMSD (`--suite docking`)**
   - Computes direct binding-site heavy-atom RMSD ($\text{\AA}$) between co-crystallized reference ligands and docked poses (success criterion: $\text{RMSD} \le 2.0\text{ \AA}$).
   - Run on a curated crystal set (e.g., PDBbind / CASF-2016):
     ```bash
     PYTHONPATH=. python3 benchmarks/run_benchmarks.py --suite docking \
       --docking-pairs ref1.pdb:pose1.pdbqt ref2.pdb:pose2.pdbqt
     ```

4. **Hardware Auto-Tuning Crossover (`--suite hardware`)**
   - Audits CPU OpenMP thread capping (`<=4` threads `<500` atoms, `<=8` threads `<2,000` atoms) vs. GPU offload across system sizes (`250` to `80,000` atoms).
   - **Important:** The default `3,000`-atom Auto Mode threshold is a **configurable empirical heuristic**, not a universal optimum. Actual crossover depends on GPU architecture (Intel Arc OpenSYCL vs. NVIDIA CUDA vs. AMD ROCm), PME workload, and cutoff settings, and can be adjusted in **Settings**.

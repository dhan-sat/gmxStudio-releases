# gmxStudio 3.9.0 Complete User Guide

**Software Title:** gmxStudio: An Integrated Software Suite for Molecular Dynamics, Docking, and Structural Analysis

**Author:** Dhananjay Sateesh

**DOI:** `https://doi.org/10.5281/zenodo.25491136`

**License:** Proprietary, free for academic and non-commercial research.

## 1. Installation and First Launch

### 1.1 Linux (Debian 12 and Ubuntu 24.04)

1. Install the Debian package:

   ```
   sudo apt update && sudo apt install -y ./dist/gmxstudio_3.9.0_all.deb
   
   ```

2. Install external scientific engines needed for your workflows:

   ```
   sudo apt install -y gromacs autodock-vina openbabel ffmpeg
   
   ```

3. Verify the installation and probe installed backends:

   ```
   gmxstudio-cli capabilities --markdown
   
   ```

4. Launch the desktop application:

   ```
   gmxstudio
   
   ```

### 1.2 Windows x64 Portable and Installer Builds

1. Build on a Windows x64 host using PowerShell:

   ```
   powershell -ExecutionPolicy Bypass -File packaging\windows\build_windows.ps1 -Version 3.9.0
   
   ```

2. Extract `gmxStudio-3.9.0-win64-portable.zip` to a local folder and run `gmxStudio.exe`.

3. Install external binaries (GROMACS, AutoDock Vina, Open Babel) on `PATH` or configure their executable paths inside **Settings**.

### 1.3 First-Launch Preflight Check

1. Open **Settings** from the navigation bar.

2. Click **Open System & Dependency Preflight Manager** to verify Python packages and external executables.

3. Click **Inspect Live Capability & Backend Evidence Matrix** to review live probe results, detected versions, evidence tiers (Tier 1 through Tier 5 plus Experimental), and known limitations.

## 2. Project Creation, Schema v3, and Checksums

gmxStudio stores every simulation workspace in a structured directory with a `project.json` manifest (Schema v3).

### 2.1 Creating a New Project

1. Open **New Simulation** from the navigation bar.

2. Enter a project name and choose a parent workspace folder.

3. Select the system profile (Soluble Protein, Protein-Ligand Complex, Membrane Protein, or Martini 3 Coarse-Grained).

4. Click **Create Project**. gmxStudio creates numbered stage directories (`01_input` through `09_exports`) and writes `project.json`.

### 2.2 Opening and Migrating Legacy v1/v2 Projects

1. Open **Project Manager** and select a project directory.

2. When loading a Schema v1 or v2 project, gmxStudio copies `project.json` to `project.v2.bak.json`, verifies the backup SHA-256 against the source file, records the migration timestamp and hash in `migration_history`, and writes the migrated v3 manifest atomically.

3. If the backup file cannot be created or fails hash verification, loading stops with an error rather than overwriting the original file.

### 2.3 Verifying Project Integrity from the CLI

```
gmxstudio-cli project /path/to/project --validate --json

```

This command checks every registered artifact path and compares on-disk SHA-256 checksums against `artifact_manifests`. It returns exit code `0` only when all files exist and all hashes match.

## 3. Structure Import, Preparation, and Diagnostics

### 3.1 Fetching Structures Online

1. Open **Structures** in the GUI or run `gmxstudio-cli fetch-structure`.

2. Select a source: **RCSB PDB**, **AlphaFold DB**, or **PubChem**.

3. Search by PDB ID, UniProt accession, protein name, or compound name, then download into the project `01_input` folder.

   ```
   gmxstudio-cli fetch-structure 1UBQ --source rcsb --download --out-dir ./01_input
   
   ```

### 3.2 Cleaning Structures and Running Preparation Diagnostics

1. In **Structures**, load a PDB, mmCIF, or GRO file.

2. Choose chains to retain, solvent removal, ion removal, ligand removal, alternate-conformation resolution, and hydrogen stripping.

3. Click **Prepare & Export Structure**. gmxStudio writes `<name>_prepared.pdb` and runs `generate_structure_prep_report()`.

4. Run the same auditable report from the command line:

   ```
   gmxstudio-cli prepare receptor.pdb --json
   
   ```

   The report lists alternate locations, missing heavy atoms, chain breaks, non-standard residues, coordinated metals, crystallographic waters, and protonation warnings without modifying the input file silently.

### 3.3 Attaching Pre-Parameterized Ligands

1. In **Structures**, click **Attach Pre-Built Ligand (.itp + .gro)** to select individual GROMACS topology and coordinate files.

2. For packaged archives from CHARMM-GUI, ACPYPE, or ATB, click **Import Pre-Parameterized Ligand Bundle (.zip)**. gmxStudio validates archive paths against traversal and symlinks before extracting into the workspace.

## 4. Molecular Docking (AutoDock Vina and Experimental gmxDock-T)

AutoDock Vina is the default docking engine. Built-in `gmxDock-T` is labeled **Experimental** and requires explicit selection.

### 4.1 Running Standard Docking with AutoDock Vina

1. Open **Docking** from the navigation bar.

2. Select the prepared receptor PDB and one or more ligand files (`.sdf`, `.mol2`, `.pdb`, or `.pdbqt`).

3. Confirm the engine selector is set to **AutoDock Vina (Default)**.

4. Define the binding box using one of two methods:

   * Enter center `(X, Y, Z)` and box size `(SX, SY, SZ)` in Angstroms.

   * Click **Run Pocket Finder** to detect binding cavities on the receptor and populate box coordinates automatically.

5. Set exhaustiveness, number of output modes, and random seed.

6. Click **Run Docking**. gmxStudio converts inputs via Open Babel, invokes `vina`, parses native scores in `kcal/mol`, writes `docking_summary.csv`, and writes `screening_manifest.json` with per-ligand input SHA-256 hashes.

### 4.2 Using Experimental gmxDock-T Modes

1. Change the engine selector to **gmxDock-T (Experimental Built-in)**.

2. Choose a mode:

   * **Standard Small-Molecule:** 5-channel 3D receptor grid potentials (`vdw_heavy`, `vdw_h`, `elec`, `hbond`, `hydrophobic`) with Biased Probability Monte Carlo and torsion-space L-BFGS-B minimization.

   * **4D Ensemble Induced-Fit:** Supply multiple receptor conformer PDBs to sample across discrete receptor states.

   * **Covalent Tether:** Specify a receptor target atom as `CHAIN:RESNUM:ATOM` (example: `A:145:SG`) to apply a harmonic tether restraint.

   * **Protein-Protein 3D FFT:** Rigid-body cross-correlation search for macromolecular complexes.

3. Optional: Check **Experimental Heuristic PLIF Index (Not Trained ML)** to attach the transparent 3D geometric contact index (`PLIF_Heuristic_Index` column in CSV). This index is a deterministic geometric formula, not a trained neural network and not a binding probability.

### 4.3 Command-Line Docking and Dry-Run Validation

Validate inputs and inspect the resolved binding grid before launching:

```
gmxstudio-cli dock --receptor receptor.pdb --ligand lig.sdf --out-dir ./dock_out --engine vina --dry-run --json

```

Remove `--dry-run` to execute the docking run.

### 4.4 Connectivity-Constrained Symmetry-Aware RMSD

When benchmarking redocked poses against a reference pose, `compute_symmetry_aware_rmsd()` builds the heavy-atom covalent bond graph, enumerates exact adjacency-preserving graph automorphisms, rejects improper chiral inversions, and returns the minimum heavy-atom RMSD in Angstroms. Symmetric groups such as flipped phenyl rings align to `0.0 A`, while chemically distinct atoms of the same element are never swapped.

## 5. Force Fields, System Building, and MD Parameters

### 5.1 Selecting a Force Field and Water Model

1. Open **Force Field** from the navigation bar.

2. Select an installed GROMACS force field (example: `amber99sb-ildn`, `charmm27`, `oplsaa`) or Martini 3 (`martini3001` bundled offline).

3. Select a compatible water model. gmxStudio enforces force-field and water-model compatibility and refuses silent swaps.

4. Install external force fields into managed `GMXLIB` via CLI:

   ```
   gmxstudio-cli fetch-ff charmm36-jul2022
   
   ```

### 5.2 Solvation, Box Geometry, and Ions

1. Open **System Builder**.

2. Set box type (`dodecahedron`, `cubic`, `triclinic`, or `octahedron`) and minimum solute-to-wall padding in nanometers.

3. Set ionic strength in molar (default `0.15 M` NaCl) and neutralization.

### 5.3 Configuring Simulation Stages (EM, NVT, NPT, Production)

1. Open **Parameters**.

2. Configure timestep (`dt`), temperature (`K`), pressure (`bar`), thermostat (`V-rescale`), barostat (`C-rescale` or `Parrinello-Rahman`), and duration in picoseconds or nanoseconds.

3. Review generated `.mdp` files directly in **File Editor** before running.

### 5.4 Hardware Execution Mode

1. Open **Settings**.

2. Set **Hardware Execution Mode**:

   * **Auto:** Runs systems below the configured atom threshold (default `3,000` atoms) on CPU OpenMP and offloads larger systems to GPU/SYCL when available.

   * **Force GPU / XPU:** Always appends GPU offload flags.

   * **Force CPU Only:** Restricts `mdrun` to CPU threads.

## 6. Running Simulations (GUI Autopilot and CLI)

### 6.1 GUI Batch Pipeline

1. Open **Batch Pipeline (Autopilot)**.

2. Verify all stages (`pdb2gmx`, `editconf`, `solvate`, `genion`, `EM`, `NVT`, `NPT`, `Production`).

3. Click **Start Pipeline**. Live console logs stream in the bottom dock, and checkpoints (`.cpt`) are preserved for crash recovery.

### 6.2 End-to-End CLI Pipeline

```
gmxstudio-cli run \
  --input receptor_prepared.pdb \
  --workspace ./runs \
  --name ubq_test \
  --ff amber99sb-ildn \
  --water tip3p \
  --em-steps 2000 \
  --nvt-ps 10 \
  --npt-ps 10 \
  --prod-ps 100

```

## 7. 3D OpenGL Molecular Viewer and Geometry Measurements

### 7.1 Interactive 3D Inspection

1. Open **3D Viewer**.

2. Load any `.pdb`, `.gro`, `.cif`, `.mol2`, or `.sdf` file, plus optional `.xtc`/`.trr` trajectory frames.

3. Switch representations (Cartoon, Stick, Sphere, Surface, Molecular Lipophilicity Potential) and click atoms using depth-aware ray-sphere picking.

4. Export a ChimeraX visualization script with quoted paths when external rendering is needed.

### 7.2 Bounded Atom Selection and Exact Geometry CLI

Evaluate selections using the non-executable selection grammar (`all`, `protein`, `backbone`, `heavy`, `water`, `ion`, `ligand`, `chain`, `resname`, `resid`, `element`, `name`, `and`, `or`, `not`, parentheses):

```
gmxstudio-cli measure receptor.pdb \
  --selection "chain A and resid 10 and (name N or name CA or name C)" \
  --mode angle --json

```

Supported modes:

* `select`: Returns matched atom count.

* `distance`: Exact Euclidean distance in Angstroms (requires 2 atoms).

* `angle`: Exact bond angle in degrees (requires 3 atoms).

* `dihedral`: Signed IUPAC dihedral angle in degrees in `[-180, 180]` (requires 4 atoms).

## 8. Trajectory Analysis and Dynamics Studio

### 8.1 Standard GROMACS Trajectory Analysis

1. Open **Analysis**.

2. Select `.tpr`, `.xtc`, and `.edr` files.

3. Click **Select Recommended** for your system profile (all-atom or Martini 3) or check individual metrics (RMSD, RMSF, Radius of Gyration, SASA, Hydrogen Bonds, Minimum Distance, Secondary Structure, Energy Terms).

4. Click **Run Selected Analyses**. Plots and numeric CSV summaries save to `08_analysis`.

### 8.2 Dynamics & FEL Studio

Open **Graphics Studio** to access four plotting tabs:

1. **8-Metric Graphical Dynamics:** Plot and compare multi-replica `.xvg` time series across up to 8 metrics in one layout.

2. **11-Mode FEL Visualizer:** Parse GROMACS `g_sham` `.xpm` free-energy matrices, export summary statistics, and render 2D/3D contour and surface plots.

3. **3D Ramachandran Mapper:** Parse `gmx rama` `.xvg` torsion outputs and generate 2D/3D density landscapes.

4. **SHAM Multi-Format CV Merger:** Combine two collective-variable `.xvg` files into a GROMACS-ready two-column input file for `gmx sham`.

## 9. Umbrella Sampling WHAM PMF and Experimental Validation

### 9.1 Umbrella Sampling WHAM with Contiguous Block Bootstrap

1. Prepare a JSON configuration listing each umbrella window (`window_id`, `center`, `force_constant` in `kJ/(mol * unit^2)`, and either `xvg_path` pointing to a GROMACS `pullx.xvg` file or an inline `samples` list):

   ```
   {
     "temperature_k": 300.0,
     "n_bins": 40,
     "n_bootstrap": 50,
     "windows": [
       {"window_id": "w0", "center": 0.5, "force_constant": 1000.0, "xvg_path": "win0/pullx.xvg", "column": 1, "discard_fraction": 0.1},
       {"window_id": "w1", "center": 0.6, "force_constant": 1000.0, "xvg_path": "win1/pullx.xvg", "column": 1, "discard_fraction": 0.1}
     ]
   }
   
   ```

2. Run from **Analysis -> Umbrella WHAM PMF (JSON/XVG)** or from the CLI:

   ```
   gmxstudio-cli wham --config wham_windows.json --temperature 300 --bins 40 --bootstrap 50 --json
   
   ```

3. Inspect `converged`, `min_adjacent_overlap` (warns if `< 0.05`), `block_size_used`, `pmf_kj_mol`, and `pmf_bootstrap_se_kj_mol`.

### 9.2 Comparing Simulated Observables Against Experimental Data

1. Prepare an experimental CSV or TSV with columns `id`, `observed`, and optional `uncertainty`.

2. Prepare a simulated JSON file mapping each `id` to its simulated value.

3. Run from **Analysis -> Compare vs Experimental CSV/TSV** or from the CLI:

   ```
   gmxstudio-cli compare-exp \
     --experimental exp_dg.csv \
     --simulated sim_dg.json \
     --observable dG_bind \
     --unit kJ/mol \
     --citation "DOI:10.1000/example" \
     --conditions "298 K, pH 7.4, 150 mM NaCl" \
     --json
   
   ```

4. Both GUI and CLI reject datasets missing observable name, physical unit, source citation, or sample conditions. Output includes `rmse`, `mae`, `pearson_r`, `reduced_chi2`, and per-item residuals.

## 10. Protein Aggregation and IDP Ensemble Workbench

1. Open **Aggregation** from the navigation bar.

2. Load multi-chain or multi-replica trajectory files.

3. Run oligomer cluster-size tracking, inter-chain contact maps, end-to-end distance (`Ree`) and persistence length (`Lp`) distributions, and replica convergence diagnostics.

4. Export figures and tabular CSV outputs into the project folder.

## 11. Workflow DAGs and HPC Scheduler Scripts

### 11.1 Durable Workflow DAG Execution

`WorkflowDAG` runs multi-step pipelines in topological order and persists state to a JSON checkpoint file. Before skipping a previously completed node on resume, the engine verifies two conditions:

1. The SHA-256 `input_fingerprint` (task type, canonical node parameters, and SHA-256 hashes of all upstream input files) matches the recorded run.

2. Every recorded output file exists on disk and matches its stored SHA-256 hash.

Changing a parameter or modifying an upstream file invalidates the node and forces re-execution. If an upstream node fails and is later fixed, downstream nodes that were skipped automatically run on the next execution.

Validate a DAG file from the CLI:

```
gmxstudio-cli workflow --dag-json pipeline_dag.json --json

```

### 11.2 Injection-Safe SLURM and PBS Batch Scripts

Generate a previewable batch script from **Advanced & HPC** or via CLI:

```
gmxstudio-cli workflow \
  --scheduler slurm \
  --job-name ubq_prod \
  --workdir /scratch/user/ubq_prod \
  --partition gpu \
  --cpus 16 \
  --gpus 1 \
  --walltime 12:00:00 \
  --memory-gb 32 \
  --cmd gmx mdrun -deffnm md -s md.tpr

```

Directive fields (`partition`, `walltime`) are validated against a strict character allowlist (`[A-Za-z0-9_.:-]+`) to block newline and header injection, while working directories and command arguments are shell-quoted with `shlex.quote()`.

## 12. File Editor and Sequence/Cheminformatics Tools

* **File Editor:** Open and edit `.mdp`, `.top`, `.itp`, `.gro`, `.pdb`, and `.sh` files with GROMACS syntax highlighting, line numbers, and Find/Replace.

* **Modeling & Chemistry:** Run sequence alignment, IUPAC-validated point mutation records, structure quality audits, and ligand descriptor filtering without silent fallback charges.

## 13. Quick CLI Reference

| Command | Purpose | 
| ----- | ----- | 
| `gmxstudio-cli env` | Print detected CPU, RAM, GPU, and GROMACS info | 
| `gmxstudio-cli capabilities --json` | Probe live backends and evidence tiers | 
| `gmxstudio-cli fetch-structure <query>` | Search and download from RCSB, AlphaFold DB, or PubChem | 
| `gmxstudio-cli fetch-ff <key>` | Install external force field into managed `GMXLIB` | 
| `gmxstudio-cli prepare <pdb> --json` | Generate auditable structure preparation diagnostics | 
| `gmxstudio-cli measure <pdb> --selection ...` | Run bounded atom selection and distance/angle/dihedral math | 
| `gmxstudio-cli project <dir> --validate` | Validate Schema v3 project paths and SHA-256 checksums | 
| `gmxstudio-cli dock --receptor ... --ligand ...` | Validate (`--dry-run`) or run docking | 
| `gmxstudio-cli run --input ... --workspace ...` | Execute an end-to-end GROMACS MD pipeline | 
| `gmxstudio-cli wham --config <json>` | Solve WHAM PMF with contiguous block bootstrap | 
| `gmxstudio-cli compare-exp ...` | Compute RMSE, MAE, Pearson r, and reduced chi^2 | 
| `gmxstudio-cli workflow ...` | Validate a DAG JSON or render a SLURM/PBS script | 

Run `gmxstudio-cli <subcommand> --help` for full option lists.
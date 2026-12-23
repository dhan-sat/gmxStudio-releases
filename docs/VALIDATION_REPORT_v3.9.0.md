# gmxStudio v3.9.0 Validation & Release Verification Report

**Application**: gmxStudio: An Integrated Software Suite for Molecular Dynamics, Docking, and Structural Analysis  
**Version**: 3.9.0  
**Date**: December 23, 2026  
**Verified Environment**: Linux x86_64 (Debian 12), Python 3.11.2, PyQt6, PyOpenGL 3.1.6, NumPy 2.1.3, SciPy 1.15.2, Matplotlib 3.10.1, GROMACS `2022.5-Debian_2022.5_2`, AutoDock Vina `1.2.3`, Open Babel `3.1.1`, FFmpeg `5.1.9`, `xvfb-run`

---

## 1. Automated Test Suite Summary (Offline-Safe vs. Network-Dependent)

| Suite Partition | Tests Run | Passed | Failures | Errors | Skipped | Notes |
|---|---:|---:|---:|---:|---:|---|
| **Offline-Safe Suite** | **106** | **106** | 0 | 0 | 0 | Runs cleanly with zero internet access under `xvfb-run` |
| **Network-Dependent Test** | **1** | **1** | 0 | 0 | 0 | `test_gmxstudio.TestRemoteFetchAndDependencyManager.test_remote_catalogs_and_pubchem_query` (requires live internet access to PubChem/RCSB) |
| **Combined Total** | **107** | **107** | 0 | 0 | 0 | 100% pass in online environment; 106/106 pass in air-gapped environments |

### Native `QDockWidget` & Enhanced Sampling Regression Coverage (`tests/test_v390_ui_redesign_and_windows.py` — 11 Tests)
1. `test_design_tokens_and_dual_theme_qss`: Dark/Light `DesignTokens`, `build_unified_qss()`, and `StatusBadge` live re-theming.
2. `test_all_18_modules_are_native_qdockwidgets`: Verifies `centralWidget() is None`, `isDockNestingEnabled() is True`, and all 18 modules are distinct `ModuleDockWidget(QDockWidget)` instances with unique `objectName`s, `AllDockWidgetAreas`, and movable/floatable/closable flags.
3. `test_float_preserves_live_state_and_close_redocks_cleanly`: Mutates live `DockingView` fields, floats the dock, verifies `Floating` badge and state preservation, closes the floating dock (`close()`), and confirms clean re-docking with zero state loss.
4. `test_split_side_by_side_and_vertical_and_resize`: Splits `Molecular Docking` and `3D Viewer` horizontally side-by-side (`splitDockWidget`), asserts they are NOT tabified (`d2 not in tabifiedDockWidgets(d1)`), resizes via `resizeDocks()`, and splits `Trajectory Analysis` vertically below.
5. `test_tabify_multiple_modules_and_visible_tabbed_state`: Tabifies `Structure & Ligands` with `Force Field & Topology`, confirms membership in `tabifiedDockWidgets()`, and verifies visible `Tabbed` state badges.
6. `test_multi_module_detach_and_redock_all`: Floats multiple modules simultaneously and restores all via `redock_all_modules()`.
7. `test_workspace_presets_preserve_scientific_parameters`: Cycles all 7 presets (`Simulation`, `Structure & Modeling`, `Docking`, `Analysis`, `Aggregation`, `HPC`, `Split Compare`) and confirms scientific parameters remain untouched.
8. `test_offscreen_monitor_recovery_clamps_rect`: Confirms positive and negative off-screen coordinates clamp onto visible monitors.
9. `test_layout_persistence_roundtrip_and_corrupt_recovery`: Saves `schema_version: 2` JSON (`QMainWindow.saveState()`, floating geometries, split/tab groups), mutates layout, restores via `restore_workspace_layout()`, and verifies corrupt JSON never raises.
10. `test_advanced_sampling_protocol_dropdown_and_template_exports`: Cycles all 5 protocols in `AdvancedSimulationView` (`Standard`, `Umbrella`, `REMD`, `Alchemical FEP`, `PLUMED Metadynamics`), verifies live REMD ladder and 11-window FEP lambda schedule previews, and confirms real `[Template / Export-Only]` file generation (`md_pull.mdp`, `run_remd.sh`, `run_fep_bar.sh`, `plumed.dat`).
11. `test_tab_bar_ampersand_escaping_and_command_palette`: Confirms `&&` escaping across all 18 top tabs and verifies `CommandPaletteDialog` filtering/execution.

---

## 2. Scientific & Security Hardening Verification

- **HPC Scheduler Validation**: Strict regex allowlist rejecting newlines, shell metacharacters, and `#SBATCH`/`#PBS` directive injection.
- **WHAM Uncertainty**: True contiguous block bootstrap (`wham_block_bootstrap`) with explicit block-size reporting; correlated trajectory errors are not underestimated by i.i.d. resampling.
- **Topology-Aware RMSD**: Bond-graph / connectivity-aware isomorphism mapping prevents cross-atom mismatches across chemically distinct atoms.
- **Project Migration Safety**: Atomic backup verification before v3 schema migration and explicit manifest write on migration.
- **Heuristic Labeling**: Experimental docking (`gmxDock-T`) and scoring (`HeuristicPLIFScorer`) clearly labeled Experimental with zero ML/Neural Consensus wording in CSV exports or UI.
- **Workflow Resume Fingerprinting**: SHA-256 input + parameter + output fingerprinting prevents stale output reuse.
- **Windows Build Default**: `packaging/windows/build_windows.ps1` defaults to `3.9.0`.
- **Full Dependency SBOM**: `dist/SBOM_LICENSES.json` enumerates installed Python packages and native tools with versions and hashes.

---

## 3. Refreshed v3.9.0 Screenshot Manifest (`docs/screenshots/`)

All legacy v3.6.0 `.jpg` screenshots were removed and replaced with live v3.9.0 captures from the running PyQt6 desktop application:

| File | Description |
|---|---|
| `docs/screenshots/00_workbench_showcase.png` | 4-panel v3.9.0 composite showcase (Dashboard Dark, Alchemical FEP, Side-by-Side Split, Tabified Group) |
| `docs/screenshots/01_dashboard_dark.png` | Dark theme Dashboard in the native `QDockWidget` workbench (`STORAGE` metric, 7-step workflow, 3x3 module cards) |
| `docs/screenshots/02_dashboard_light.png` | Light theme Dashboard with contrast-checked telemetry pills and native dock title bar |
| `docs/screenshots/03_advanced_hpc_fep.png` | Advanced & HPC module with live Alchemical FEP 11-window lambda schedule and `[Template / Export-Only]` generator |
| `docs/screenshots/04_molecular_docking.png` | Molecular Docking module verified for zero right-edge clipping at laptop width |
| `docs/screenshots/05_split_docked_modules.png` | True side-by-side split native `QDockWidget`s (`Molecular Docking` + `Advanced & HPC`) |
| `docs/screenshots/06_tabified_dock_group.png` | Native tabified dock group (`Structure & Ligands`, `Force Field & Topology`, `System & Membrane`) with `Tabbed` state badge |
| `docs/screenshots/07_floating_module_window.png` | Floating native `QDockWidget` (`Trajectory Analysis`) with `Floating` badge and `Re-Dock` action |

---

## 4. Manual Interaction Checklist (Drag / Float / Split / Tabify / Re-Dock / Restore)

1. **Drag to Float**: Grab the `:: <Module Name>` dock title bar and drag outside the main window; badge switches to `Floating`.
2. **Drag to Split**: Drag a floating module's title bar onto the left, right, top, or bottom edge of any visible module until the Qt dock drop preview appears, then release to split side-by-side or top-to-bottom.
3. **Drag to Tabify**: Drag a floating module's title bar directly onto the center of another module's title bar to create a native tabbed group; both badges switch to `Tabbed`.
4. **Menu / Title-Bar Quick Actions**: Click `Split` on any module title bar (or right-click any top tab, or open `Window -> Split Side-by-Side With / Tabify Active Module With`) to arrange panels without dragging.
5. **Safe Close**: Click `x` on any floating module window; it re-docks cleanly into the main window without cancelling running jobs or clearing unsaved inputs.
6. **Persist & Restore**: Select `Window -> Save Current Layout`, rearrange or reset panels, then select `Window -> Restore Saved Layout` (or relaunch gmxStudio) to restore dock geometry, splits, tab groups, and floating positions clamped to visible monitors.

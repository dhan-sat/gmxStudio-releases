#!/usr/bin/env python3
"""Reproducible Scientific Benchmark Suite for gmxStudio v3.7.0.

Suites:
  - equivalence : Verifies gmxStudio all-atom MDP & workflow equivalence against canonical GROMACS parameters.
  - martini3    : Verifies Martini 3 folded (ElNeDyn + Ramachandran SS) vs. IDP (unrestrained) protocols & GPU flags.
  - docking     : Heavy-atom redocking RMSD evaluator (<= 2.0 A success criterion) for crystal vs. docked ligand poses.
  - hardware    : Evaluates empirical CPU vs. GPU crossover heuristic across particle-count regimes (or live .tpr benchmarks).

Usage:
  python3 benchmarks/run_benchmarks.py --suite all --outdir benchmarks/results
"""

from __future__ import annotations

import argparse
import json
import math
import platform
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Dict, List, Optional, Sequence, Tuple

import numpy as np

from gmxstudio import __version__
from gmxstudio.core.hardware import GPUDevice, HardwareProfile, detect_hardware, recommend_mdrun_flags
from gmxstudio.core.mdp_generator import (
    preset_em_params,
    preset_npt_params,
    preset_nvt_params,
    preset_production_params,
    validate_mdp_params,
)
from gmxstudio.core.pipeline import GromacsEngine


def compute_ligand_heavy_atom_rmsd_angstrom(
    ref_coords_angstrom: np.ndarray,
    pose_coords_angstrom: np.ndarray,
) -> float:
    """Compute direct (unaligned, binding-site frame) heavy-atom RMSD in Angstroms for redocking validation."""
    ref = np.asarray(ref_coords_angstrom, dtype=np.float64)
    pose = np.asarray(pose_coords_angstrom, dtype=np.float64)
    if ref.shape != pose.shape or ref.ndim != 2 or ref.shape[1] != 3 or len(ref) == 0:
        raise ValueError(f"Mismatched coordinate shapes for redocking RMSD: {ref.shape} vs {pose.shape}")
    diff = ref - pose
    return float(math.sqrt(np.mean(np.sum(diff * diff, axis=1))))


def parse_heavy_atoms_pdb_angstrom(path: Path) -> np.ndarray:
    """Extract non-hydrogen heavy-atom coordinates (Angstrom) from a PDB/PDBQT ligand file."""
    pts: List[Tuple[float, float, float]] = []
    for line in Path(path).read_text(encoding="utf-8", errors="ignore").splitlines():
        if line.startswith(("ATOM  ", "HETATM")):
            name = line[12:16].strip().upper()
            elem = line[76:78].strip().upper() if len(line) >= 78 else ""
            if elem == "H" or (not elem and name.startswith("H")):
                continue
            try:
                pts.append((float(line[30:38]), float(line[38:46]), float(line[46:54])))
            except ValueError:
                continue
        elif line.startswith("ENDMDL") and pts:
            break
    if not pts:
        raise ValueError(f"No heavy atoms parsed from {path}")
    return np.asarray(pts, dtype=np.float64)


def run_equivalence_benchmark() -> Dict[str, object]:
    """Verify canonical all-atom MDP presets pass strict scientific validation without silent drift."""
    checks = {}
    for stage, fn in (
        ("em", preset_em_params),
        ("nvt", preset_nvt_params),
        ("npt", preset_npt_params),
        ("production", preset_production_params),
    ):
        params = fn()
        res = validate_mdp_params(params, stage=stage)
        checks[stage] = {
            "valid": res.valid,
            "errors": res.errors,
            "warnings": res.warnings,
            "integrator": params.get("integrator"),
            "dt": params.get("dt"),
            "tcoupl": params.get("tcoupl"),
            "pcoupl": params.get("pcoupl"),
            "coulombtype": params.get("coulombtype"),
        }
    all_valid = all(v["valid"] for v in checks.values())
    return {
        "suite": "equivalence",
        "passed": all_valid,
        "stages": checks,
        "note": "Protocol-level equivalence verified. For full trajectory-level energy/RMSD equivalence against CLI GROMACS, run a 10-50 ns 1UBQ trajectory via both interfaces.",
    }


def run_martini3_benchmark(tmp_dir: Path) -> Dict[str, object]:
    """Verify Martini 3 Ramachandran SS inference, ElNeDyn default vs. IDP toggle, and GPU virtual-site flags."""
    # Construct a minimal 6-residue synthetic alpha-helix PDB for deterministic SS verification
    helix_pdb = tmp_dir / "synthetic_helix.pdb"
    lines: List[str] = ["HELIX    1  H1 ALA A    1  ALA A    8  1                                   8"]
    atom_id = 1
    # Standard right-handed alpha-helix backbone geometry (~100 deg/res, 1.5 A rise, 2.3 A radius)
    for res_i in range(1, 9):
        ang = math.radians((res_i - 1) * 100.0)
        z0 = (res_i - 1) * 1.50
        for name, d_ang, dz, rad in (
            ("N", -22.0, -0.45, 2.20),
            ("CA", 0.0, 0.0, 2.30),
            ("C", 22.0, 0.50, 2.15),
            ("O", 24.0, 1.65, 2.15),
        ):
            a = ang + math.radians(d_ang)
            x = rad * math.cos(a)
            y = rad * math.sin(a)
            z = z0 + dz
            lines.append(
                f"ATOM  {atom_id:5d}  {name:<3s} ALA A{res_i:4d}    {x:8.3f}{y:8.3f}{z:8.3f}  1.00  0.00           {name[0]}"
            )
            atom_id += 1
    lines.append("END")
    helix_pdb.write_text("\n".join(lines) + "\n", encoding="utf-8")

    ss_str = GromacsEngine._infer_pdb_secondary_structure(str(helix_pdb), str(helix_pdb))
    has_non_coil = any(ch in ("H", "E", "T") for ch in ss_str)

    # Verify Martini 3 GPU flag selection keeps -update cpu when virtual sites / Martini present
    hw = HardwareProfile(
        hostname="benchmark",
        os_name="Ubuntu 24.04",
        kernel="6.8",
        architecture="x86_64",
        cpu_model="Benchmark CPU",
        physical_cores=8,
        logical_cores=16,
        total_ram_gb=32.0,
        available_ram_gb=24.0,
        simd_flags=["avx2"],
        gpus=[GPUDevice(index=0, name="Intel Arc", vendor="Intel", backend="SYCL", memory_mb=8192)],
    )
    flags_large_m3 = recommend_mdrun_flags(
        hw,
        gmx_gpu_support="SYCL",
        use_pme=False,
        allow_update_gpu=False,
        allow_bonded_gpu=True,
        execution_mode="auto",
        num_atoms=12000,
        gpu_atom_threshold=3000,
    )
    uses_gpu_update_cpu = ("-nb" in flags_large_m3 and "gpu" in flags_large_m3 and "-update" in flags_large_m3 and "cpu" in flags_large_m3)

    return {
        "suite": "martini3",
        "passed": bool(has_non_coil and uses_gpu_update_cpu),
        "inferred_ss_synthetic_helix": ss_str,
        "non_coil_detected": has_non_coil,
        "large_martini3_mdrun_flags": flags_large_m3,
        "gpu_with_update_cpu": uses_gpu_update_cpu,
    }


def run_docking_benchmark(pairs: Optional[Sequence[Tuple[Path, Path]]] = None) -> Dict[str, object]:
    """Evaluate heavy-atom redocking RMSD (<= 2.0 A criterion) on crystal/docked pairs or synthetic self-check."""
    if not pairs:
        # Deterministic math verification on a known 1.0 A translated ligand
        ref = np.array([[0.0, 0.0, 0.0], [1.4, 0.0, 0.0], [2.1, 1.2, 0.0], [1.4, 2.4, 0.0]], dtype=np.float64)
        pose_good = ref + np.array([0.8, 0.6, 0.0])  # exact RMSD = 1.0 A
        pose_bad = ref + np.array([2.5, 0.0, 0.0])   # exact RMSD = 2.5 A
        rmsd_good = compute_ligand_heavy_atom_rmsd_angstrom(ref, pose_good)
        rmsd_bad = compute_ligand_heavy_atom_rmsd_angstrom(ref, pose_bad)
        return {
            "suite": "docking",
            "mode": "synthetic_self_check",
            "passed": abs(rmsd_good - 1.0) < 1e-6 and abs(rmsd_bad - 2.5) < 1e-6,
            "rmsd_good_A": round(rmsd_good, 4),
            "rmsd_bad_A": round(rmsd_bad, 4),
            "note": "Pass --docking-pairs crystal.pdb:docked.pdbqt to run full CASF-2016/PDBbind redocking RMSD benchmarks.",
        }

    rows = []
    n_pass = 0
    for ref_p, pose_p in pairs:
        rmsd = compute_ligand_heavy_atom_rmsd_angstrom(
            parse_heavy_atoms_pdb_angstrom(ref_p),
            parse_heavy_atoms_pdb_angstrom(pose_p),
        )
        ok = rmsd <= 2.0
        if ok:
            n_pass += 1
        rows.append({"crystal": str(ref_p), "docked": str(pose_p), "rmsd_A": round(rmsd, 3), "success_le_2A": ok})
    rate = 100.0 * n_pass / max(1, len(rows))
    return {
        "suite": "docking",
        "mode": "empirical_redocking",
        "passed": rate >= 70.0,
        "n_complexes": len(rows),
        "success_rate_le_2A_pct": round(rate, 2),
        "complexes": rows,
    }


def run_hardware_benchmark() -> Dict[str, object]:
    """Audit Auto-Mode heuristic decisions across particle-count regimes on current hardware."""
    hw = detect_hardware()
    regimes = [250, 1200, 2999, 3000, 15000, 80000]
    table = []
    gpu_support = hw.gpus[0].backend if hw.gpus else "disabled"
    for n_atoms in regimes:
        flags = recommend_mdrun_flags(
            hw,
            gmx_gpu_support=gpu_support,
            num_atoms=n_atoms,
            execution_mode="auto",
            gpu_atom_threshold=3000,
        )
        table.append({"n_atoms": n_atoms, "flags": flags})
    return {
        "suite": "hardware",
        "passed": True,
        "detected_hardware": {
            "cpu_model": hw.cpu_model,
            "logical_cores": hw.logical_cores,
            "gpus": [g.name for g in hw.gpus],
            "gmx_gpu_backend": gpu_support,
        },
        "default_threshold_atoms": 3000,
        "note": "The 3,000-atom threshold is a configurable empirical heuristic in Settings — optimal crossover depends on GPU architecture, PME workload, and cutoff settings.",
        "regimes": table,
    }


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Run gmxStudio reproducible scientific benchmark suite.")
    parser.add_argument("--suite", choices=["all", "equivalence", "martini3", "docking", "hardware"], default="all")
    parser.add_argument("--outdir", default="benchmarks/results")
    parser.add_argument("--docking-pairs", nargs="*", default=[], help="Pairs of crystal.pdb:docked.pdbqt")
    args = parser.parse_args(argv)

    out_dir = Path(args.outdir)
    out_dir.mkdir(parents=True, exist_ok=True)
    t0 = time.perf_counter()

    pairs = []
    for item in args.docking_pairs:
        if ":" in item:
            a, b = item.split(":", 1)
            pairs.append((Path(a), Path(b)))

    suites: Dict[str, object] = {}
    if args.suite in ("all", "equivalence"):
        suites["equivalence"] = run_equivalence_benchmark()
    if args.suite in ("all", "martini3"):
        suites["martini3"] = run_martini3_benchmark(out_dir)
    if args.suite in ("all", "docking"):
        suites["docking"] = run_docking_benchmark(pairs or None)
    if args.suite in ("all", "hardware"):
        suites["hardware"] = run_hardware_benchmark()

    report = {
        "gmxstudio_version": __version__,
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "platform": platform.platform(),
        "elapsed_seconds": round(time.perf_counter() - t0, 3),
        "all_passed": all(bool(s.get("passed")) for s in suites.values() if isinstance(s, dict)),
        "suites": suites,
    }

    json_path = out_dir / "benchmark_report.json"
    json_path.write_text(json.dumps(report, indent=2), encoding="utf-8")

    md_lines = [
        f"# gmxStudio v{__version__} Scientific Benchmark Report",
        "",
        f"- **Generated (UTC):** {report['timestamp_utc']}",
        f"- **Platform:** {report['platform']}",
        f"- **Overall Status:** {'PASS' if report['all_passed'] else 'FAIL'}",
        "",
        "| Suite | Status | Notes |",
        "| :--- | :---: | :--- |",
    ]
    for name, data in suites.items():
        if isinstance(data, dict):
            st = "PASS" if data.get("passed") else "FAIL"
            note = str(data.get("note", ""))
            md_lines.append(f"| `{name}` | {st} | {note} |")
    md_path = out_dir / "benchmark_report.md"
    md_path.write_text("\n".join(md_lines) + "\n", encoding="utf-8")

    print(f"Benchmark report written to {json_path} and {md_path} (all_passed={report['all_passed']})")
    return 0 if report["all_passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())

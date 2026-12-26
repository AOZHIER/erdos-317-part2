"""Portable end-to-end verification runner for Erdős #317 Part 2 (v0.3.1-preprint).

Runs all 14 v0.2.0 and v0.3.x exact arithmetic verification scripts using the
current Python interpreter, with zero workspace-specific paths and zero
floating-point proof inputs.
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = ROOT / "scripts"

# (script_name, extra_args, requires_sympy)
CHECKS: list[tuple[str, list[str], bool]] = [
    ("verify_erdos317_part2.py", [], False),
    ("replay.py", [], False),
    ("check.py", [], True),
    ("verify_317.py", [], True),
    ("verify_e317_mixed.py", [], True),
    ("verify_e317_reciprocity.py", [], True),
    ("verify_corrected_mn_crt.py", [], False),
    ("verify_closure_constants.py", [], False),
    ("verify_closure_main_theorems.py", [], False),
    ("verify_param_130.py", [], True),
    ("verify_R_mh_kernel.py", [], False),
    ("verify_R_mh_step_function.py", [], False),
    ("verify_generalized_kernels.py", [], False),
    ("verify_hnf_multikernel.py", ["--n", "60", "90"], True),
]


def main() -> int:
    out_path = ROOT / "checks" / "v030_verification.txt"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    chunks: list[str] = [f"SCRIPT_COUNT={len(CHECKS)}"]
    overall = 0
    for name, args, _ in CHECKS:
        cmd = [sys.executable, "-B", "-X", "utf8", str(SCRIPTS_DIR / name), *args]
        proc = subprocess.run(
            cmd,
            cwd=str(ROOT),
            text=True,
            capture_output=True,
            timeout=300,
        )
        label = " ".join([name, *args]).strip()
        chunks.append(f"### {label}\nEXIT={proc.returncode}\n{proc.stdout}{proc.stderr}".rstrip())
        print(f"{label}: EXIT={proc.returncode}", flush=True)
        if proc.returncode != 0:
            overall = proc.returncode or 1
    chunks.append(f"OVERALL_EXIT={overall}")
    out_path.write_text("\n\n".join(chunks) + "\n", encoding="utf-8", newline="\n")
    print(f"OVERALL_EXIT={overall}")
    return overall


if __name__ == "__main__":
    raise SystemExit(main())

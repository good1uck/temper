#!/usr/bin/env python3
"""Temper Meta-Gate 2: Verify CLI contract (--help exits 0; gates exit non-zero on invalid input)."""

import argparse
import subprocess
import sys
from pathlib import Path


def run_cmd(cmd: list[str], cwd: Path) -> subprocess.CompletedProcess:
    return subprocess.run(
        cmd,
        cwd=str(cwd),
        capture_output=True,
        text=True,
        timeout=20,
    )


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Meta-Gate 2: Verify core/*.py CLI scripts obey --help and non-zero failure exit contracts."
    )
    parser.add_argument("--target", required=True, help="Path to the target kit repository.")
    args = parser.parse_args()

    root = Path(args.target).resolve()
    core_dir = root / "core"
    if not core_dir.is_dir():
        print(f"[FAIL] Missing core/ directory in {root}", file=sys.stderr)
        return 1

    scripts = sorted(p for p in core_dir.glob("*.py") if not p.name.startswith("_"))
    if not scripts:
        print(f"[FAIL] No Python CLI scripts found under {core_dir}. At least one gate/tool script is required.", file=sys.stderr)
        return 1

    errors: list[str] = []
    checked = 0

    for script in scripts:
        checked += 1
        rel = script.relative_to(root).as_posix()

        # Contract 1: --help must succeed with exit code 0 and print usage
        try:
            res_help = run_cmd([sys.executable, str(script), "--help"], cwd=root)
        except Exception as exc:
            errors.append(f"[CLI-HELP] {rel} crashed on --help: {exc}")
            continue

        if res_help.returncode != 0:
            errors.append(
                f"[CLI-HELP] {rel} --help exited with {res_help.returncode} (expected 0). stderr: {res_help.stderr.strip()}"
            )
        elif "usage:" not in res_help.stdout.lower():
            errors.append(f"[CLI-HELP] {rel} --help produced no standard usage text.")

        # Contract 2: Gate scripts must fail with non-zero exit code when given invalid/missing input
        if script.name.startswith(("gate_", "lint_")):
            probe = run_cmd([sys.executable, str(script), "--nonexistent-temper-flag"], cwd=root)
            if probe.returncode == 0:
                errors.append(
                    f"[GATE-FAKE] {rel} returned exit code 0 on invalid arguments! "
                    "Hard gates MUST exit non-zero on failure."
                )

    if errors:
        print(f"[FAIL] check_cli_contract.py found {len(errors)} violation(s) across {checked} script(s):", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print(f"[PASS] check_cli_contract.py: all {checked} script(s) in '{root.name}/core/' obey CLI contracts.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Hard Gate for Code Factory: Execute build/lint/test commands and fail fast on non-zero exit."""

import argparse
import subprocess
import sys
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Run one or more build/lint/smoke commands inside a project directory as a hard quality gate."
    )
    parser.add_argument("--cwd", required=True, help="Project working directory.")
    parser.add_argument(
        "--cmd",
        action="append",
        required=True,
        help="Shell command to execute (can be specified multiple times; runs sequentially).",
    )
    parser.add_argument("--timeout", type=int, default=180, help="Per-command timeout in seconds (default: 180).")
    args = parser.parse_args()

    cwd = Path(args.cwd).resolve()
    if not cwd.is_dir():
        print(f"[FAIL] Project directory does not exist: {cwd}", file=sys.stderr)
        return 1

    for idx, cmd in enumerate(args.cmd, start=1):
        print(f"[RUN {idx}/{len(args.cmd)}] {cmd}")
        try:
            res = subprocess.run(cmd, cwd=str(cwd), shell=True, timeout=args.timeout)
        except subprocess.TimeoutExpired:
            print(f"[FAIL] Command timed out after {args.timeout}s: {cmd}", file=sys.stderr)
            return 1

        if res.returncode != 0:
            print(f"[FAIL] Command exited with {res.returncode}: {cmd}", file=sys.stderr)
            return res.returncode

    print(f"[PASS] gate_build_smoke.py: all {len(args.cmd)} command(s) succeeded.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

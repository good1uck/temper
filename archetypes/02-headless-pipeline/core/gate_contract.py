#!/usr/bin/env python3
"""Hard Gate for Headless Pipeline: Validate stage JSON contracts."""

import argparse
import json
import sys
from pathlib import Path

STAGE_SCHEMAS = {
    "input": ("run_id", "topic", "source_ref"),
    "output": ("run_id", "title", "body", "artifacts"),
    "review": ("run_id", "verdict", "issues"),
}


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate headless pipeline JSON stage contract files.")
    parser.add_argument("--file", required=True, help="Path to the stage JSON file.")
    parser.add_argument("--stage", required=True, choices=list(STAGE_SCHEMAS.keys()), help="Pipeline stage name.")
    args = parser.parse_args()

    p = Path(args.file)
    if not p.is_file():
        print(f"[FAIL] Contract file not found: {p}", file=sys.stderr)
        return 1

    try:
        data = json.loads(p.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        print(f"[FAIL] Invalid JSON in {p}: {exc}", file=sys.stderr)
        return 1

    if not isinstance(data, dict):
        print(f"[FAIL] Top-level JSON in {p} must be an object.", file=sys.stderr)
        return 1

    errors: list[str] = []
    for key in STAGE_SCHEMAS[args.stage]:
        if key not in data or data[key] in (None, ""):
            errors.append(f"Missing or empty required field '{key}' for stage '{args.stage}'.")

    if args.stage == "review":
        verdict = data.get("verdict")
        if verdict not in ("PASS", "REJECT"):
            errors.append(f"Invalid verdict '{verdict}'. Expected 'PASS' or 'REJECT'.")
        if verdict == "REJECT":
            issues = data.get("issues")
            if not isinstance(issues, list) or len(issues) == 0:
                errors.append("When verdict is 'REJECT', 'issues' must be a non-empty list.")
            else:
                errors.append(f"Review gate rejected output with {len(issues)} issue(s): {issues}")

    if errors:
        print(f"[FAIL] gate_contract.py ({args.stage}) failed for {p}:", file=sys.stderr)
        for e in errors:
            print(f"  - {e}", file=sys.stderr)
        return 1

    print(f"[PASS] gate_contract.py: '{p}' passed '{args.stage}' contract.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

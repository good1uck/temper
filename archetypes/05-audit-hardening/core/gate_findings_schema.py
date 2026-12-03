#!/usr/bin/env python3
"""Hard Gate for Audit & Hardening: Validate findings.json schema and optionally block on P0 findings."""

import argparse
import json
import sys
from pathlib import Path

VALID_SEVERITIES = {"P0", "P1", "P2"}
REQUIRED_ITEM_KEYS = ("id", "severity", "location", "description", "remediation")


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate audit findings.json structure and P0 release gate.")
    parser.add_argument("--findings", required=True, help="Path to findings.json.")
    parser.add_argument(
        "--fail-on-p0",
        action="store_true",
        help="Return non-zero if any P0 finding remains (use during post-remediation verification).",
    )
    args = parser.parse_args()

    p = Path(args.findings)
    if not p.is_file():
        print(f"[FAIL] Findings file not found: {p}", file=sys.stderr)
        return 1

    try:
        data = json.loads(p.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        print(f"[FAIL] Invalid JSON in {p}: {exc}", file=sys.stderr)
        return 1

    errors: list[str] = []
    if not data.get("run_id") or not data.get("target"):
        errors.append("Top-level 'run_id' and 'target' are required.")

    findings = data.get("findings")
    if not isinstance(findings, list):
        errors.append("Top-level 'findings' must be a JSON array.")
        findings = []

    p0_count = 0
    for idx, item in enumerate(findings):
        if not isinstance(item, dict):
            errors.append(f"findings[{idx}] must be an object.")
            continue
        for key in REQUIRED_ITEM_KEYS:
            if not item.get(key):
                errors.append(f"findings[{idx}] missing required field '{key}'.")
        sev = item.get("severity")
        if sev not in VALID_SEVERITIES:
            errors.append(f"findings[{idx}] invalid severity '{sev}' (expected P0/P1/P2).")
        if sev == "P0":
            p0_count += 1

    if args.fail_on_p0 and p0_count > 0:
        errors.append(f"Release blocked: {p0_count} P0 finding(s) remain unresolved.")

    if errors:
        print(f"[FAIL] gate_findings_schema.py rejected {p}:", file=sys.stderr)
        for e in errors:
            print(f"  - {e}", file=sys.stderr)
        return 1

    print(f"[PASS] gate_findings_schema.py: {len(findings)} finding(s) validated (P0={p0_count}).")
    return 0


if __name__ == "__main__":
    sys.exit(main())

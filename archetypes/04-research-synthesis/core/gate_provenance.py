#!/usr/bin/env python3
"""Hard Gate for Research Synthesis: Verify every [EV-xx] citation in report.md exists in evidence.jsonl."""

import argparse
import json
import re
import sys
from pathlib import Path

CITE_PATTERN = re.compile(r"\[(EV-[A-Za-z0-9_-]+)\]")
REQUIRED_EV_KEYS = ("id", "source", "fact")


def load_evidence(path: Path) -> tuple[set[str], list[str]]:
    ids: set[str] = set()
    errors: list[str] = []
    for lineno, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        line = raw.strip()
        if not line:
            continue
        try:
            obj = json.loads(line)
        except json.JSONDecodeError as exc:
            errors.append(f"evidence.jsonl:{lineno} invalid JSON: {exc}")
            continue
        for key in REQUIRED_EV_KEYS:
            if not obj.get(key):
                errors.append(f"evidence.jsonl:{lineno} missing required field '{key}'.")
        ev_id = obj.get("id")
        if ev_id:
            if ev_id in ids:
                errors.append(f"evidence.jsonl:{lineno} duplicate evidence id '{ev_id}'.")
            ids.add(ev_id)
    return ids, errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify report citations against evidence.jsonl provenance ledger.")
    parser.add_argument("--evidence", required=True, help="Path to evidence.jsonl.")
    parser.add_argument("--report", required=True, help="Path to report.md.")
    parser.add_argument("--min-citations", type=int, default=1, help="Minimum unique citations required (default: 1).")
    args = parser.parse_args()

    ev_path = Path(args.evidence)
    rp_path = Path(args.report)
    if not ev_path.is_file():
        print(f"[FAIL] Evidence file not found: {ev_path}", file=sys.stderr)
        return 1
    if not rp_path.is_file():
        print(f"[FAIL] Report file not found: {rp_path}", file=sys.stderr)
        return 1

    ev_ids, errors = load_evidence(ev_path)
    report_text = rp_path.read_text(encoding="utf-8")
    cited = set(CITE_PATTERN.findall(report_text))

    if len(cited) < args.min_citations:
        errors.append(
            f"Report contains only {len(cited)} citation(s) (minimum required: {args.min_citations}). "
            "Cite facts using [EV-01] format."
        )

    dangling = sorted(cited - ev_ids)
    if dangling:
        errors.append(f"Hallucinated / dangling citations not in evidence.jsonl: {', '.join(dangling)}")

    if errors:
        print(f"[FAIL] gate_provenance.py failed:", file=sys.stderr)
        for e in errors:
            print(f"  - {e}", file=sys.stderr)
        return 1

    print(f"[PASS] gate_provenance.py: {len(cited)} unique citation(s) verified against {len(ev_ids)} evidence entries.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Hard Gate for Interactive Studio: Validate output_manifest.json completeness and artifact existence."""

import argparse
import json
import sys
from pathlib import Path

REQUIRED_KEYS = ("run_id", "style", "artifact_path", "preview_approved")


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Validate studio output manifest, HITL approval flag, and generated artifact file."
    )
    parser.add_argument("--manifest", required=True, help="Path to output_manifest.json.")
    parser.add_argument("--max-duration", type=float, default=600.0, help="Max allowed duration in seconds.")
    args = parser.parse_args()

    manifest_path = Path(args.manifest)
    if not manifest_path.is_file():
        print(f"[FAIL] Manifest not found: {manifest_path}", file=sys.stderr)
        return 1

    try:
        data = json.loads(manifest_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        print(f"[FAIL] Invalid JSON in {manifest_path}: {exc}", file=sys.stderr)
        return 1

    errors: list[str] = []
    for key in REQUIRED_KEYS:
        if key not in data:
            errors.append(f"Missing required field '{key}'.")

    if data.get("preview_approved") is not True:
        errors.append("HITL violation: 'preview_approved' must be true before final gate pass.")

    duration = data.get("duration_sec")
    if duration is not None and (not isinstance(duration, (int, float)) or duration <= 0 or duration > args.max_duration):
        errors.append(f"Invalid 'duration_sec': {duration} (must be > 0 and <= {args.max_duration}).")

    art_rel = data.get("artifact_path")
    if art_rel:
        art_path = Path(art_rel)
        if not art_path.is_absolute():
            # Allow relative to CWD or manifest parent
            if not art_path.exists() and not (manifest_path.parent / art_rel).exists():
                errors.append(f"Artifact file does not exist: '{art_rel}'.")
        elif not art_path.exists():
            errors.append(f"Artifact file does not exist: '{art_rel}'.")

    if errors:
        print(f"[FAIL] gate_spec_check.py rejected {manifest_path}:", file=sys.stderr)
        for e in errors:
            print(f"  - {e}", file=sys.stderr)
        return 1

    print(f"[PASS] gate_spec_check.py: manifest '{manifest_path}' and artifact verified.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

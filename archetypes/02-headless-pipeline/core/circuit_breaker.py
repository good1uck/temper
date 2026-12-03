#!/usr/bin/env python3
"""Circuit Breaker CLI: Track per-run failures and trip after max retries (default: 2)."""

import argparse
import json
import sys
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser(description="Manage a per-run circuit breaker to prevent infinite retry loops.")
    parser.add_argument("--state", required=True, help="Path to breaker state JSON file.")
    parser.add_argument("--max-failures", type=int, default=2, help="Max failures before tripping (default: 2).")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--record-fail", action="store_true", help="Increment failure counter and check trip state.")
    group.add_argument("--reset", action="store_true", help="Reset failure counter to 0.")
    group.add_argument("--status", action="store_true", help="Print current breaker state.")
    args = parser.parse_args()

    state_path = Path(args.state)
    if state_path.is_file():
        state = json.loads(state_path.read_text(encoding="utf-8"))
    else:
        state = {"failures": 0, "max_failures": args.max_failures, "tripped": False}

    state["max_failures"] = args.max_failures

    if args.reset:
        state["failures"] = 0
        state["tripped"] = False
    elif args.record_fail:
        state["failures"] = int(state.get("failures", 0)) + 1
        state["tripped"] = state["failures"] >= args.max_failures

    state_path.parent.mkdir(parents=True, exist_ok=True)
    state_path.write_text(json.dumps(state, indent=2), encoding="utf-8", newline="\n")

    if state["tripped"]:
        print(
            f"[TRIPPED] Circuit breaker tripped ({state['failures']}/{state['max_failures']} failures). "
            "Abort run and escalate to human.",
            file=sys.stderr,
        )
        return 2

    print(f"[OK] Circuit breaker closed ({state['failures']}/{state['max_failures']} failures).")
    return 0


if __name__ == "__main__":
    sys.exit(main())

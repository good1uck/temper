#!/usr/bin/env python3
"""Temper Meta-Gate 1: Static hygiene, structure, budget, secret & link linter for Agent Domain Kits."""

import argparse
import re
import sys
from pathlib import Path

IGNORE_DIRS = {".git", "__pycache__", ".venv", "node_modules", "work", "dist", "archetypes"}
SCAN_EXTS = {".md", ".py", ".sh", ".json", ".yaml", ".yml", ".toml", ".txt"}

ABS_PATH_PATTERNS = [
    re.compile(r"(?<![A-Za-z0-9_])[A-Za-z]:\\(?:Users|Program Files|Projects|Work|AGY|Desktop|Documents)[^\s`'\"\)]*", re.IGNORECASE),
    re.compile(r"(?<![A-Za-z0-9_])/(?:Users|home)/[A-Za-z0-9._-]+/[^\s`'\"\)]*"),
]

SECRET_PATTERNS = [
    ("OpenAI/API-like Key", re.compile(r"\bsk-[A-Za-z0-9_-]{20,}\b")),
    ("GitHub PAT", re.compile(r"\bghp_[A-Za-z0-9]{30,}\b")),
    ("AWS Access Key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("Private Key Block", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----")),
]

PLACEHOLDER_PATTERN = re.compile(r"\{\{KIT_[A-Z_]+\}\}")
MD_LINK_PATTERN = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
HTML_IMG_SRC_PATTERN = re.compile(r'<img\b[^>]*\bsrc=["\']([^"\']+)["\']', re.IGNORECASE)
BACKTICK_PATH_PATTERN = re.compile(r"`((?:playbooks|core|assets|plugin)/[A-Za-z0-9._/-]+\.(?:md|py|sh|json|jsonl|yaml|yml))`")


def is_ignored(path: Path, root: Path) -> bool:
    rel = path.relative_to(root)
    return any(part in IGNORE_DIRS for part in rel.parts)


def check_structure(root: Path, errors: list[str]) -> list[Path]:
    for req in ("AGENTS.md", "README.md"):
        if not (root / req).is_file():
            errors.append(f"[STRUCTURE] Missing required root file: {req}")

    if not (root / "core").is_dir():
        errors.append("[STRUCTURE] Missing required directory: core/")

    if not (root / "playbooks").is_dir():
        errors.append("[STRUCTURE] Missing required directory: playbooks/")

    skills = sorted((root / "plugin").rglob("SKILL.md")) if (root / "plugin").exists() else []
    if not skills:
        errors.append("[STRUCTURE] Missing thin skill entrypoint: plugin/skills/<slug>/SKILL.md")
    return skills


def check_budgets(root: Path, skills: list[Path], max_skill_lines: int, max_agents_lines: int, errors: list[str]):
    agents_file = root / "AGENTS.md"
    if agents_file.is_file():
        lines = len(agents_file.read_text(encoding="utf-8").splitlines())
        if lines > max_agents_lines:
            errors.append(
                f"[BUDGET] AGENTS.md has {lines} lines (limit: {max_agents_lines}). "
                "Move detailed SOP rules into playbooks/*.md."
            )

    for skill in skills:
        lines = len(skill.read_text(encoding="utf-8").splitlines())
        if lines > max_skill_lines:
            rel = skill.relative_to(root).as_posix()
            errors.append(
                f"[BUDGET] {rel} has {lines} lines (limit: {max_skill_lines}). "
                "Keep SKILL.md thin; move workflow logic to AGENTS.md and playbooks/."
            )


def check_file_hygiene(root: Path, errors: list[str]):
    for path in sorted(root.rglob("*")):
        if not path.is_file() or is_ignored(path, root):
            continue
        if path.suffix.lower() not in SCAN_EXTS:
            continue

        rel = path.relative_to(root).as_posix()
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue

        for lineno, line in enumerate(text.splitlines(), start=1):
            if "temper:ignore" in line:
                continue

            if PLACEHOLDER_PATTERN.search(line) and path.name != "scaffold.py":
                errors.append(f"[PLACEHOLDER] Unresolved template token at {rel}:{lineno} -> {line.strip()}")

            for pat in ABS_PATH_PATTERNS:
                m = pat.search(line)
                if m and path.name != "lint_kit.py":
                    errors.append(
                        f"[ABS-PATH] Hardcoded local absolute path at {rel}:{lineno} -> '{m.group(0)}'. "
                        "Replace with relative path or CLI argument."
                    )

            for label, pat in SECRET_PATTERNS:
                if pat.search(line) and path.name != "lint_kit.py":
                    errors.append(f"[SECRET] Potential {label} found at {rel}:{lineno}. Remove immediately.")

        if path.suffix.lower() == ".md":
            check_markdown_refs(root, path, text, errors)


def check_markdown_refs(root: Path, md_path: Path, text: str, errors: list[str]):
    rel_md = md_path.relative_to(root).as_posix()

    for m in MD_LINK_PATTERN.finditer(text):
        target = m.group(1).strip()
        if not target or target.startswith(("http://", "https://", "mailto:", "#")):
            continue
        clean = target.split("#", 1)[0].strip()
        if not clean or "<" in clean or "*" in clean:
            continue
        resolved = (md_path.parent / clean).resolve()
        if not resolved.exists():
            errors.append(f"[DEAD-LINK] {rel_md} links to missing path '{clean}'.")

    for m in BACKTICK_PATH_PATTERN.finditer(text):
        ref = m.group(1)
        if "*" in ref or "<" in ref:
            continue
        if not (root / ref).exists():
            errors.append(f"[DEAD-REF] {rel_md} references missing repo file '{ref}'.")

    for m in HTML_IMG_SRC_PATTERN.finditer(text):
        src = m.group(1).strip()
        if not src or src.startswith(("http://", "https://", "data:", "#")):
            continue
        clean = src.split("#", 1)[0].split("?", 1)[0].strip()
        if not clean or "<" in clean or "*" in clean:
            continue
        resolved = (md_path.parent / clean).resolve()
        if not resolved.exists():
            errors.append(f"[DEAD-IMG] {rel_md} references missing image '{clean}'.")


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Meta-Gate 1: Lint an Agent Domain Kit for structure, budgets, hygiene, secrets, and dead links."
    )
    parser.add_argument("--target", required=True, help="Path to the target kit repository to lint.")
    parser.add_argument("--max-skill-lines", type=int, default=100, help="Max allowed lines for SKILL.md (default: 100).")
    parser.add_argument("--max-agents-lines", type=int, default=150, help="Max allowed lines for AGENTS.md (default: 150).")
    args = parser.parse_args()

    root = Path(args.target).resolve()
    if not root.is_dir():
        print(f"[ERROR] Target directory does not exist: {root}", file=sys.stderr)
        return 1

    errors: list[str] = []
    skills = check_structure(root, errors)
    check_budgets(root, skills, args.max_skill_lines, args.max_agents_lines, errors)
    check_file_hygiene(root, errors)

    if errors:
        print(f"[FAIL] lint_kit.py found {len(errors)} issue(s) in {root.name}:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print(f"[PASS] lint_kit.py: '{root.name}' passed all structure, budget, hygiene, and link checks.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

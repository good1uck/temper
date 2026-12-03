#!/usr/bin/env python3
"""Temper Scaffold CLI: Instantiate a new Agent-native domain kit from one of the 5 archetypes."""

import argparse
import re
import shutil
import sys
from pathlib import Path

TEXT_EXTENSIONS = {
    ".md", ".py", ".sh", ".json", ".jsonl", ".yaml", ".yml",
    ".toml", ".txt", ".gitignore", ".env", ".example",
}

def get_archetypes_dir() -> Path:
    return Path(__file__).resolve().parent.parent / "archetypes"

def list_archetypes(arch_dir: Path) -> list[str]:
    if not arch_dir.exists():
        return []
    return sorted(
        p.name for p in arch_dir.iterdir()
        if p.is_dir() and not p.name.startswith(".")
    )

def validate_slug(slug: str) -> bool:
    return bool(re.fullmatch(r"[a-z0-9][a-z0-9-]{1,48}", slug))

def render_placeholders(text: str, replacements: dict[str, str]) -> str:
    for k, v in replacements.items():
        text = text.replace(k, v)
    return text

def scaffold_kit(archetype: str, name: str, slug: str, out_dir: Path, desc: str, force: bool) -> int:
    arch_dir = get_archetypes_dir()
    available = list_archetypes(arch_dir)
    if archetype not in available:
        print(f"[ERROR] Unknown archetype '{archetype}'.", file=sys.stderr)
        print(f"Available archetypes: {', '.join(available)}", file=sys.stderr)
        return 1

    if not validate_slug(slug):
        print(
            f"[ERROR] Invalid slug '{slug}'. Use lowercase kebab-case (a-z, 0-9, '-'), length 2-49.",
            file=sys.stderr,
        )
        return 1

    if out_dir.exists():
        if not force:
            print(
                f"[ERROR] Output directory '{out_dir}' already exists. Pass --force to overwrite.",
                file=sys.stderr,
            )
            return 1
        shutil.rmtree(out_dir)

    src_dir = arch_dir / archetype
    replacements = {
        "{{KIT_NAME}}": name,
        "{{KIT_SLUG}}": slug,
        "{{KIT_ENV_VAR}}": f"{slug.upper().replace('-', '_')}_HOME",
        "{{KIT_DESC}}": desc,
        "{{ARCHETYPE}}": archetype,
    }

    created_files = 0
    for src_path in sorted(src_dir.rglob("*")):
        rel_parts = [render_placeholders(part, replacements) for part in src_path.relative_to(src_dir).parts]
        dst_path = out_dir.joinpath(*rel_parts)

        if src_path.is_dir():
            dst_path.mkdir(parents=True, exist_ok=True)
            continue

        dst_path.parent.mkdir(parents=True, exist_ok=True)
        if src_path.suffix.lower() in TEXT_EXTENSIONS or src_path.name in {"LICENSE", ".gitignore"}:
            raw = src_path.read_text(encoding="utf-8")
            dst_path.write_text(render_placeholders(raw, replacements), encoding="utf-8", newline="\n")
        else:
            shutil.copy2(src_path, dst_path)
        created_files += 1

    print(f"[OK] Scaffolded '{name}' ({slug}) from archetype '{archetype}'.")
    print(f"     Location : {out_dir.resolve()}")
    print(f"     Files    : {created_files}")
    print("Next steps:")
    print(f"  1. Fill playbooks/, assets/, and core/ scripts based on EXTRACTION_PLAN.md")
    print(f"  2. Run: python core/lint_kit.py --target {out_dir}")
    print(f"  3. Run: python core/check_cli_contract.py --target {out_dir}")
    return 0

def main() -> int:
    parser = argparse.ArgumentParser(
        description="Scaffold a new Agent-native domain kit from a Temper workflow archetype."
    )
    parser.add_argument("--list", action="store_true", help="List all available workflow archetypes and exit.")
    parser.add_argument("--archetype", help="Archetype folder name (e.g. 01-interactive-studio).")
    parser.add_argument("--name", help="Human-readable kit name (e.g. 'Short Video Studio').")
    parser.add_argument("--slug", help="Kebab-case identifier (e.g. short-video-studio).")
    parser.add_argument("--out", help="Destination directory for the new kit repository.")
    parser.add_argument("--desc", default="Agent 原生垂类工作流套件。", help="One-line description of the kit.")
    parser.add_argument("--force", action="store_true", help="Overwrite destination directory if it exists.")

    args = parser.parse_args()
    arch_dir = get_archetypes_dir()

    if args.list:
        print("Available Temper archetypes:")
        for a in list_archetypes(arch_dir):
            print(f"  - {a}")
        return 0

    missing = [flag for flag in ("archetype", "name", "slug", "out") if not getattr(args, flag)]
    if missing:
        print(f"[ERROR] Missing required arguments: {', '.join('--' + m for m in missing)}", file=sys.stderr)
        parser.print_usage(sys.stderr)
        return 2

    return scaffold_kit(
        archetype=args.archetype,
        name=args.name,
        slug=args.slug,
        out_dir=Path(args.out),
        desc=args.desc,
        force=args.force,
    )

if __name__ == "__main__":
    sys.exit(main())

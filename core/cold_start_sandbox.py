#!/usr/bin/env python3
"""Temper Clean-Room Sandbox Builder: Export an isolated copy of a kit and emit 3-tier cold-start prompts."""

import argparse
import shutil
import sys
import tempfile
from pathlib import Path

EXCLUDE_DIRS = {".git", "__pycache__", ".venv", "node_modules", "work", "dist"}


def copy_clean_kit(src: Path, dst: Path) -> int:
    count = 0
    for item in sorted(src.rglob("*")):
        rel = item.relative_to(src)
        if any(part in EXCLUDE_DIRS for part in rel.parts):
            continue
        target = dst / rel
        if item.is_dir():
            target.mkdir(parents=True, exist_ok=True)
        else:
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(item, target)
            count += 1
    return count


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Create an isolated clean-room sandbox copy of a kit for zero-context cold-start verification."
    )
    parser.add_argument("--target", required=True, help="Path to the domain kit to verify.")
    parser.add_argument("--sandbox-dir", help="Optional explicit directory for the sandbox (defaults to system temp).")
    args = parser.parse_args()

    src = Path(args.target).resolve()
    if not (src / "AGENTS.md").is_file():
        print(f"[ERROR] '{src}' does not look like a valid kit (missing AGENTS.md).", file=sys.stderr)
        return 1

    if args.sandbox_dir:
        sandbox = Path(args.sandbox_dir).resolve()
        if sandbox.exists():
            shutil.rmtree(sandbox)
        sandbox.mkdir(parents=True, exist_ok=True)
    else:
        sandbox = Path(tempfile.mkdtemp(prefix=f"temper-sandbox-{src.name}-"))

    kit_copy = sandbox / src.name
    copied = copy_clean_kit(src, kit_copy)

    print(f"[OK] Clean-room sandbox created ({copied} files copied, zero git/work residue).")
    print(f"     Sandbox Path: {kit_copy}")
    print()
    print("=== 梯度 1：最小闭环冷启动 Prompt（复制进全新空白会话） ===")
    print(f"请在目录 `{kit_copy}` 中先通读 `AGENTS.md`，不要依赖任何外部历史上下文。")
    print("请严格按照仓库规范和门禁流程，用最小规模的示例主题跑通一次完整闭环，并汇报每一步门禁的退出码。")
    print()
    print("=== 梯度 2：门禁硬度压测 Prompt（建议切中/低档推理模型执行） ===")
    print(f"请在目录 `{kit_copy}` 中运行一次测试，故意制造一项缺字段或违规输入，验证 `core/` 里的硬门禁能否返回非 0 报错并拦截流程，然后再按报错修复至退出码 0。")
    print()
    print("=== 梯度 3：全新主题解耦验收 Prompt ===")
    print(f"请在目录 `{kit_copy}` 中使用一个与原项目完全无关的新主题跑完整流程，检查输出中是否存在旧项目的硬编码残留。")
    return 0


if __name__ == "__main__":
    sys.exit(main())

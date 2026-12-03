<p align="center">
  English | <a href="README_ZH.md">简体中文</a>
</p>

[← Back to README](../README.md)

# Temper: Five Workflow Archetypes

You do not need ninety-nine flashy templates. Almost every agent workflow that ships digital files converges on these **five core archetypes**. Pick the wrong one and the flow feels forced. Pick the right one and the skeleton cuts about 70% of the design cost up front.

## Selection matrix

| ID / directory | Archetype | Fit | Control flow | Gate shape |
| :--- | :--- | :--- | :--- | :--- |
| `01-interactive-studio` | **Interactive Studio** | Short films from code, Blender 3D, audio / motion, visual design, brand assets | Brief → pick style assets → preview cut → **human sign-off** → full export | Spec hard gates + keyframe visual self-check + **mandatory HITL breakpoints** |
| `02-headless-pipeline` | **Unattended Automation Line** | Scheduled intel collection, batch short-form or image-text generation, auto podcast distribution, social scheduling | `01_in.json` → `02_draft` → hard gates → asymmetric clean-room review → `04_out` | File-contract hard checks + **Two-Strike Circuit Breaker** + independent reviewer |
| `03-code-factory` | **Software & Interactive Product Factory** | Web apps, browser extension builds and rewrites, indie games, CLI tools | Spec freeze → implementation → build/smoke hard gates → interactive / visual acceptance | Compile / test / smoke hard gates + **human playtest gate** |
| `04-research-synthesis` | **Intelligence & Deep Research Engine** | Product analysis, competitive teardown, financial reconciliation, technical diligence, literature review | Capture to disk → evidence ledger → scripted figures → citation check → report | **Anti-hallucination evidence-trace gates** (no source, no conclusion) |
| `05-audit-hardening` | **Compliance, Refactor & Security Audit Kit** | Content redaction (e.g. video-frame masking), license scans, first-pass contract review, legacy migration | **Read-only scan** → graded risk list → **signed authorization** → patch → re-verify | Risk-list schema gates + **mandatory pre-change authorization** |

## Quick decision tree

1. Need a job that runs on a schedule overnight, unattended, with nobody watching? → pick `02-headless-pipeline`.
2. The core object is existing assets or pre-release content, and the first job is finding risk, redacting, or hardening? → pick `05-audit-hardening`.
3. The deliverable is runnable code, a plugin, or a game? → pick `03-code-factory`.
4. The deliverable is an analysis or research report grounded in real data and multi-source evidence? → pick `04-research-synthesis`.
5. The deliverable is a stylized audiovisual or design work that needs a human call mid-flow? → pick `01-interactive-studio`.

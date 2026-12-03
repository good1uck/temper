<p align="center">
  <img src="docs/assets/temper-hero.jpg" alt="Temper" width="100%" />
</p>

<h1 align="center">Temper</h1>

<p align="center">
  <strong>Compile messy, battle-tested AI projects into cross-host, gate-enforced Agent-native Domain Kits.</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square" alt="Python 3.10+" />
  <img src="https://img.shields.io/badge/Dependencies-Zero-2EA043?style=flat-square" alt="Zero Dependencies" />
  <img src="https://img.shields.io/badge/Archetypes-5-D97706?style=flat-square" alt="5 Archetypes" />
  <img src="https://img.shields.io/badge/License-MIT-6E7681?style=flat-square" alt="MIT License" />
</p>

<p align="center">
  English | <a href="README_ZH.md">简体中文</a>
</p>

---

Temper is a self-hosting **Meta-Kit**. No paid LLM API. No lock-in to a particular agent client. A **Thin Skill Entrypoint**, modular playbooks, deterministic CLI gates, and five workflow archetypes let any coding agent — Claude Code, Copilot CLI, Codex, OpenCode, Doubao Workbench, Orca, and the rest — distill hard-won project experience and compile it into an **Agent-native Domain Kit**. The result is Repo-as-Workflow: the repository *is* the workflow.

## Why Temper?

In heat treatment, hardening alone makes steel brittle. **Temper** locks in hardness without giving up toughness:

- **Hard shell**: deterministic scripts, file contracts, and exit-code quality gates hold the floor. Models cannot skip work or hallucinate past a gate.
- **Resilient core**: on-demand modular Markdown playbooks guide the model through live decomposition and drafting, so generalization stays intact.

Hard shell, resilient core.

## Repository layout

```text
temper/
├── README.md                        # English entry
├── README_ZH.md                     # Full Chinese mirror
├── AGENTS.md                        # Master router (Init distill & Evolve state machines)
├── docs/assets/temper-hero.jpg      # README hero image (2:1 wide)
├── plugin/skills/temper/SKILL.md    # Thin Skill Entrypoint (<80 lines; wake and hand off only)
├── playbooks/                       # Core methodology (progressive disclosure, load by stage)
│   ├── AUDIT.md                     # Stage 1: Scar Archaeology and asset inventory
│   ├── DESIGN.md                    # Stage 2: Layered architecture and archetype selection
│   ├── SINK.md                      # Stage 3: Sink-to-Gate — oral prompts become CLI hard gates
│   ├── VERIFY.md                    # Stage 4: Three-gradient Clean-Room Cold-Start Verification
│   └── EVOLVE.md                    # Incremental mode: Evolve Loop / Anti-Doc-Rot
├── core/                            # Pure Python 3, zero-dependency meta toolchain
│   ├── scaffold.py                  # Scaffold a target Agent-native Domain Kit from the five archetypes
│   ├── lint_kit.py                  # Meta-gate 1: hygiene, bloat, dead links/images, structure
│   ├── check_cli_contract.py        # Meta-gate 2: CLI help and non-zero failure exit codes
│   └── cold_start_sandbox.py        # Clean-room sandbox generator (physically isolated context)
└── archetypes/                      # Five workflow architecture templates
    ├── 01-interactive-studio/       # Interactive studio (creative / audiovisual / multimodal)
    ├── 02-headless-pipeline/        # Unattended automation line (batch / content radar)
    ├── 03-code-factory/             # Software and interactive product factory (apps / plugins / games)
    ├── 04-research-synthesis/       # Intelligence and research engine (sourcing / data / research)
    └── 05-audit-hardening/          # Compliance, refactor, and security audit kit
```

## Quick Start

### Option 1: Let a coding agent drive (recommended)

Open any coding agent in your source project or workspace and send:

> Read `<temper-path>/AGENTS.md`, then use `Init` mode to distill the current project into a standard Agent-native Domain Kit. Start with Stage 1 inventory and stop for my confirmation.

Core playbooks under `playbooks/` are currently maintained in Chinese. Mainstream coding agents can read and execute them cross-lingually, or invoke them bilingually as needed.

### Option 2: Install as a Skill

Copy `plugin/skills/temper/` into your agent's skill directory, point the `TEMPER_HOME` environment variable at this repository's root, then trigger `/temper` from any directory.

### Option 3: Call the meta toolchain directly

```bash
# 1. Scaffold a new kit from one of the five archetypes
python core/scaffold.py --archetype 02-headless-pipeline --name "AI Radar" --slug ai-radar --out ../ai-radar-kit

# 2. Run the meta hard gates against the target kit (or against Temper itself)
python core/lint_kit.py --target ../ai-radar-kit
python core/check_cli_contract.py --target ../ai-radar-kit

# 3. Export a physically isolated clean-room sandbox for Cold-Start Verification
python core/cold_start_sandbox.py --target ../ai-radar-kit
```

## Five workflow archetypes at a glance

See [archetypes/README.md](archetypes/README.md).

| Archetype | Typical use | Core mechanism |
| :--- | :--- | :--- |
| `01-interactive-studio` | Video / 3D / design / audio | Style asset library + preview keyframes + hard HITL checkpoints |
| `02-headless-pipeline` | Scheduled ingest / content lines / batch jobs | Plain-text file contracts + Two-Strike Circuit Breaker + asymmetric clean-room review |
| `03-code-factory` | Software / browser extensions / games | Spec-first + build/smoke hard gates + human UX acceptance |
| `04-research-synthesis` | Product sourcing / competitive analysis / financial research | Evidence ledger + anti-hallucination citation gates + data scripts kept separate |
| `05-audit-hardening` | Compliance pre-check / code audit / brownfield work | Read-only scan → structured risk list → signed authorization → change re-verification |

## Requirements

- Python `3.10+` (stdlib only, zero third-party dependencies; works natively on Windows, macOS, and Linux)
- Git (used during Scar Archaeology to read commit history)

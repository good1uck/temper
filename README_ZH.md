<p align="center">
  <img src="docs/assets/temper-hero.jpg" alt="Temper（回火）" width="100%" />
</p>

<h1 align="center">Temper（回火）</h1>

<p align="center">
  <strong>把跑通但杂乱的 AI 项目，淬火回火成跨宿主、带硬门禁的 Agent 原生垂类套件仓库。</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square" alt="Python 3.10+" />
  <img src="https://img.shields.io/badge/Dependencies-Zero-2EA043?style=flat-square" alt="Zero Dependencies" />
  <img src="https://img.shields.io/badge/Archetypes-5-D97706?style=flat-square" alt="5 Archetypes" />
  <img src="https://img.shields.io/badge/License-MIT-6E7681?style=flat-square" alt="MIT License" />
</p>

<p align="center">
  <a href="README.md">English</a> | 简体中文
</p>

---

`Temper` 是一个自举（Self-Hosting）的 **元套件仓库（Meta-Kit）**。它不依赖任何付费 LLM API，不绑死特定 Agent 客户端，通过 **“薄入口 Skill + 模块化手册（Playbooks） + 确定性 CLI 门禁（Core） + 5 大工作流原型（Archetypes）”**，让任意 Coding Agent（Claude Code、Copilot CLI、Codex、OpenCode、豆包工作台、Orca 等）帮你完成经验提纯与仓库编译。

## 为什么叫 Temper（回火）？

热处理工艺里，只硬化会变脆，**回火（Temper）** 是在锁住硬度的同时保留韧性：
- **外壳极硬**：用确定性脚本、文件契约和退出码门禁（Quality Gate）兜住下限，杜绝模型偷懒与幻觉。
- **内芯柔韧**：用按需加载的模块化 Markdown 手册指导大模型临场拆解与创作，保留泛化能力。

## 仓库结构

```text
temper/
├── README.md                        # 英文主入口
├── README_ZH.md                     # 中文完整镜像
├── AGENTS.md                        # 总控路由（定义 Init 沉淀 & Evolve 演进双状态机）
├── docs/assets/temper-hero.jpg      # README 首屏视觉主图（2:1 宽幅）
├── plugin/skills/temper/SKILL.md    # 极薄入口层（<80行，仅负责唤醒与移交）
├── playbooks/                       # 核心方法论手册（渐进式披露，按阶段读取）
│   ├── AUDIT.md                     # 阶段1：伤疤考古与资产盘点
│   ├── DESIGN.md                    # 阶段2：分层架构与原型选型
│   ├── SINK.md                      # 阶段3：将口头 Prompt 下沉为 CLI 与硬门禁
│   ├── VERIFY.md                    # 阶段4：三梯度净室冷启动验收
│   └── EVOLVE.md                    # 增量模式：新坑反哺母仓与规则裁剪
├── core/                            # 纯 Python 3 零依赖元工具链
│   ├── scaffold.py                  # 从 5 大原型一键生成目标垂类套件骨架
│   ├── lint_kit.py                  # 元硬门禁1：去脏扫描、防臃肿、死链/图链与结构校验
│   ├── check_cli_contract.py        # 元硬门禁2：脚本 CLI 帮助与失败非0退出码测试
│   └── cold_start_sandbox.py        # 净室沙盒生成器（物理隔离原项目上下文）
└── archetypes/                      # 5 大工作流架构原型模板
    ├── 01-interactive-studio/       # 交互式工作室流（创意/视听/多模态）
    ├── 02-headless-pipeline/        # 无人值守自动化产线（批处理/内容雷达）
    ├── 03-code-factory/             # 软件与互动产品工厂（应用/插件/小游戏）
    ├── 04-research-synthesis/       # 情报与深度研报引擎（选品/数据/调研）
    └── 05-audit-hardening/          # 合规、重构与安全审计套件（审查/脱敏/迁移）
```

## 快速上手

### 方式一：直接让 Coding Agent 驱动（推荐）

在你的源项目或工作区里打开任意 Coding Agent，发送一句话：

> 请读取 `<temper路径>/AGENTS.md`，使用 `Init` 模式把当前目录的项目沉淀为一个标准垂类套件，先执行阶段 1 盘点并停下来让我确认。

### 方式二：安装为 Skill

将 `plugin/skills/temper/` 复制到你的 Agent Skill 目录，通过环境变量 `TEMPER_HOME` 指向本仓库根目录，在任意目录触发 `/temper`。

### 方式三：手动调用底层元工具链

```bash
# 1. 从 5 大原型中脚手架生成一个新套件
python core/scaffold.py --archetype 02-headless-pipeline --name "AI Radar" --slug ai-radar --out ../ai-radar-kit

# 2. 对目标套件运行元硬门禁（也可直接校验 Temper 自身）
python core/lint_kit.py --target ../ai-radar-kit
python core/check_cli_contract.py --target ../ai-radar-kit

# 3. 导出物理隔离的净室沙盒，准备冷启动验收
python core/cold_start_sandbox.py --target ../ai-radar-kit
```

## 5 大工作流原型速览

详见 [archetypes/README_ZH.md](archetypes/README_ZH.md)。

| 原型 | 典型场景 | 核心机制 |
| :--- | :--- | :--- |
| `01-interactive-studio` | 视频/3D/设计/音频制作 | 风格资产库 + 预览关键帧 + 强人工确认断点（HITL） |
| `02-headless-pipeline` | 定时采集/内容产线/批处理 | 纯文本文件契约 + 两轮熔断 + 非对称净室审查 |
| `03-code-factory` | 软件/浏览器插件/小游戏 | Spec 先行 + 构建/冒烟硬门禁 + 交互体感人工验收 |
| `04-research-synthesis` | 选品/竞品分析/财务研报 | 证据溯源账本 + 反幻觉引文门禁 + 数据脚本分离 |
| `05-audit-hardening` | 合规预检/代码审计/存量改造 | 只读扫描 -> 结构化风险清单 -> 签字授权 -> 变更复验 |

## 依赖要求

- Python `3.10+`（仅使用标准库，零第三方依赖，Windows / macOS / Linux 原生通用）
- Git（用于伤疤考古时读取提交历史）

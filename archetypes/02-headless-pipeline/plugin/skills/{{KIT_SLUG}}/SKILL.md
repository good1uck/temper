---
name: {{KIT_SLUG}}
description: {{KIT_DESC}}
---

# {{KIT_NAME}} Skill 入口

1. 定位套件目录（环境变量 `{{KIT_ENV_VAR}}` 或当前工作区）。
2. 确认本次任务的 `run_id` 与输入文件 `01_input.json` 路径。
3. 读取 `AGENTS.md`，以无头模式完整跑完四阶段契约与熔断流程，最终输出归档路径或熔断诊断报告。

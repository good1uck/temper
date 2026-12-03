---
name: {{KIT_SLUG}}
description: {{KIT_DESC}}
---

# {{KIT_NAME}} Skill 入口

1. 定位套件目录（环境变量 `{{KIT_ENV_VAR}}` 或当前工作区）。
2. 明确待审计的目标路径（代码、文档、媒体资产等）以及本次适用的红线规则集。
3. 读取 `AGENTS.md`，先执行只读扫描并产出 `findings.json`，未经授权严禁修改源文件。

# {{KIT_NAME}}

> {{KIT_DESC}}（基于 Temper `{{ARCHETYPE}}` 无人值守自动化产线原型构建）

## 核心特性

- **纯文件契约驱动**：所有阶段通过 `work/<run_id>/` 下的 JSON/Markdown 交接，支持断点续跑，不依赖聊天记忆。
- **两轮自动熔断**：通过 `core/circuit_breaker.py` 记录失败次数，连续 2 次不通过立即止损归档。
- **非对称净室审查**：生成与验收分离，审查员仅读取磁盘产物与 `playbooks/REVIEW_CHECKLIST.md`。

## 命令行校验

```bash
python core/gate_contract.py --file assets/schemas/task_contract.example.json --stage input
```

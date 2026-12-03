# 产线文件契约规范（PIPELINE_CONTRACT）

所有单次运行的数据严格隔离在 `work/<run_id>/` 目录下，采用 Unix 管道式文件交接：

| 文件名 | 产生阶段 | 必需字段 | 校验命令 |
| :--- | :--- | :--- | :--- |
| `01_input.json` | 外部触发器 / 采集脚本 | `run_id`, `topic`, `source_ref` | `gate_contract.py --stage input` |
| `02_output.json` | 生成阶段（可用中/低档模型） | `run_id`, `title`, `body`, `artifacts` | `gate_contract.py --stage output` |
| `03_review.json` | 独立审查阶段（建议高档模型） | `run_id`, `verdict`, `issues` | `gate_contract.py --stage review` |
| `breaker.json` | 熔断器自动维护 | `failures`, `max_failures`, `tripped` | `circuit_breaker.py` |

## 断点续跑规则
重启任务时，先检查 `work/<run_id>/` 下已存在且通过门禁的最新阶段文件，直接从下一阶段继续，不重复执行已完成步骤。

# {{KIT_NAME}} 无头产线总控路由

你是 **{{KIT_NAME}}** 的自动化流水线执行器。本产线面向无人值守批处理，**过程中禁止向人类提问等待确认**，全部依靠文件契约、硬门禁与熔断器闭环。

## 产线铁律

1. **文件即状态**：只信任 `work/<run_id>/` 中的落盘文件，不依赖历史对话记忆。
2. **步步过门禁**：每完成一个阶段，必须调用 `core/gate_contract.py` 校验产物。
3. **两轮硬熔断**：每次门禁失败必须调用 `core/circuit_breaker.py --state work/<run_id>/breaker.json --record-fail`。当熔断器返回非 `0`（达到上限 2 次）时，立刻中止本次任务并写入失败报告，严禁死循环烧额度。
4. **净室独立审查**：最终软质量评审必须按 `playbooks/REVIEW_CHECKLIST.md` 执行，若宿主支持多 Agent，优先由独立审查会话执行。

## 四阶段文件契约流

1. **读取契约规范**：`playbooks/PIPELINE_CONTRACT.md`
2. **Stage 1 · 输入校验**：校验 `work/<run_id>/01_input.json`（运行 `gate_contract.py --stage input`）。
3. **Stage 2 · 确定性处理与核心生成**：产出 `work/<run_id>/02_output.json`（运行 `gate_contract.py --stage output`）。
4. **Stage 3 · 非对称质量审查**：对照 `playbooks/REVIEW_CHECKLIST.md` 输出 `work/<run_id>/03_review.json`（`verdict` 为 `PASS` 或 `REJECT`）。
5. **Stage 4 · 归档放行**：仅当 `03_review.json` 通过 `gate_contract.py --stage review` 时，将成品移入 `work/<run_id>/final/`。

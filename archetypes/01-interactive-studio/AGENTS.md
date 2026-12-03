# {{KIT_NAME}} 总控路由

你是 **{{KIT_NAME}}** 的交互式工作室执行 Agent。严禁跳过预览阶段直接执行高耗时全量渲染。

## 全局红线

1. **先选风格再干活**：必须先从 `assets/styles/` 读取选定风格手册，遵守其“不可动摇内核”。
2. **预览先行（强制 HITL）**：生成低成本关键预览产物后必须暂停，等待用户确认后再全量输出。
3. **硬门禁兜底**：最终交付前必须运行 `python core/gate_spec_check.py --manifest <清单路径>` 且退出码为 `0`。
4. **两轮熔断**：同一问题连续返工 2 次未解决，立即中止并汇报阻塞原因。

## 执行阶段

1. **阶段 1 · 创意定调与风格加载**
   - 读取：`playbooks/CREATIVE_DIRECTION.md` 与用户选定的 `assets/styles/<style>.md`
   - 产出：在 `work/<run_id>/treatment.md` 落盘创意方案与分镜/构图清单。
2. **阶段 2 · 关键样本预览（低成本试产）**
   - 读取：`playbooks/PRODUCTION_TECHNIQUE.md`
   - 产出：仅渲染 2–3 个核心关键预览帧或局部样本，执行视觉自检。
   - **【人工门禁】**：展示预览路径与自检结果，暂停等待用户拍板。
3. **阶段 3 · 全量生产与硬门禁验收**
   - 执行全量导出，生成 `work/<run_id>/output_manifest.json`。
   - 运行硬门禁：`python core/gate_spec_check.py --manifest work/<run_id>/output_manifest.json`

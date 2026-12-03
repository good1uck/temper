# {{KIT_NAME}}

> {{KIT_DESC}}（基于 Temper `{{ARCHETYPE}}` 交互式工作室原型构建）

## 工作流概览

1. 从 `assets/styles/` 选取或定制一种风格资产。
2. 先产出分镜/草图与低成本关键预览帧。
3. **人工门禁（HITL）**：确认视觉与方向无误后，再执行高耗时全量渲染/导出。
4. 运行 `core/gate_spec_check.py` 校验最终产物规格。

## 快速校验

```bash
python core/gate_spec_check.py --manifest work/demo/output_manifest.json
```

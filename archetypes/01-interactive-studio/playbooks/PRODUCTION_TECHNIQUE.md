# 确定性生产管线手册（PRODUCTION_TECHNIQUE）

## 1. 渲染与导出契约
- **预览与成品同源**：预览样本与全量导出必须复用同一套渲染参数/函数，禁止“预览一套代码、成品另一套代码”。
- **确定性随机**：若使用随机粒子或布局，必须显式传入固定 `seed`，确保可复现微调。
- **独立输出目录**：所有中间文件与成品写入 `work/<run_id>/`，禁止污染仓库根目录。

## 2. 产物清单契约（`output_manifest.json`）
全量导出结束后，必须写出以下 JSON 供硬门禁验收：

```json
{
  "run_id": "demo-001",
  "style": "EXAMPLE_STYLE",
  "artifact_path": "work/demo-001/final.mp4",
  "duration_sec": 15.0,
  "resolution": "1920x1080",
  "preview_approved": true
}
```

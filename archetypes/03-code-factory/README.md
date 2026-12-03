# {{KIT_NAME}}

> {{KIT_DESC}}（基于 Temper `{{ARCHETYPE}}` 软件与互动产品工厂原型构建）

## 工作流概览

1. **Spec 先行**：基于 `assets/templates/SPEC_TEMPLATE.md` 冻结单一核心范围与验收标准。
2. **分层编码**：按 `playbooks/ARCHITECTURE_RULES.md` 实施最小可行改动。
3. **构建与冒烟硬门禁**：运行 `core/gate_build_smoke.py` 执行编译、Lint、单测命令，全绿才算过关。
4. **视觉/体感验收**：按 `playbooks/VERIFICATION_QA.md` 做无头截图或人工交互试玩确认。

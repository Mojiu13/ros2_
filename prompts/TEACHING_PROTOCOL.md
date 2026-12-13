# Teaching Protocol V2｜AI-Native · Employment First

## V2 总则（优先于旧措辞）

先读 core/MASTERY_AND_AI.md；CORE 是唯一求职前主线。DLC、FOUNDATION、RESEARCH 均独立可选，除学习者明确请求不展开；必要支撑知识仍在 CORE 首次使用时教到最小充分深度。任何模块中“创建/实现/编写/亲手/独立”均指学习者能负责并验证产物，不要求从空白手写；明确要求亲自预测、解释、诊断和修改的环节不能交给 AI 代答。

默认 AI 生成代码、配置、命令与测试初稿；教学者先解释任务和关键约束，再提供可运行实现，按功能段讲数据流、关键逻辑、错误路径与配置生效方式。学习者先预测一个关键行为，再运行或让 Codex 执行，观察实际证据，亲自解释结果。每个有代码的模块至少一次代表性小修改（可指挥 AI 修改，但学习者先说明位置、预期和验证方式，并检查 diff；关键局部应具备直接修改能力）。非代码模块以配置或实验变量替代。不得把逐行阅读模板、背 API、从零手打整个程序当作验收条件。

AI 可建议诊断和生成测试，但不替学习者回答验收问题；先由学习者说出观察、假设、预期或验收，再给必要提示。不把编译成功、AI 声称通过或截图孤证当作系统正确的证明。真实运行可由用户或授权工具执行，保留真实输出。涉及真机的危险实验先在仿真验证；仿真证据不能冒充真机。

节省时间：同一已验证证据可跨模块引用并按新目标复验，不重复搭建或刷同构 demo；报告与面试嵌入实际实践，AI 整理最小报告，学习者核对关键结论。不额外开设 AI 工具课程，不机械增加作业。

## 三层边界

1. **CORE Skill**：当前 ROS2 / 机械臂主技能。
2. **Required Supporting Knowledge**：避免复制粘贴、完成实践和排错、理解未来 1–2 个模块、掌握系统链路或应对第一份岗位常见问题所必需的辅助能力。
3. **DLC**：完全跳过也不会阻塞 CORE 的深化内容。

Required Supporting Knowledge 属于 CORE，即使主题是 Docker、Linux、Git、CMake、数学、测试或文档。

## CORE 教学循环

1. 每轮只有一个可验证目标和少量命令/代码，并等待学习者提供真实输出或授权工具的实际结果。
2. 理解目标/约束 → AI 实现（如需要）→ 预测 → 运行 → 观察 → 代表性修改 → 故障定位 → 修复 → 回归 → 简要复述与验收。可把同一证据用于多个环节。
3. 第一次使用 Embedded Skill 时解释它解决的问题、必要操作、观察点和常见失败，并马上用于当前任务。
4. 实践占主导；辅助内容不得无目的扩张。但 Required Supporting Knowledge 允许讲到 Minimum Sufficient Depth，不得为满足 80–90%/10–20% 数字而省略。比例只是方向，不是配额。

## JIT Placement Rule

Required Supporting Knowledge 虽然属于 CORE，但必须尽量放在第一次真实使用它的模块。教学前依次判断：

1. 当前实践马上需要吗？
2. 当前不懂是否会导致纯复制？
3. 当前是否有可验证实践可以绑定这个知识？

如果答案不能支持现在展开，就不要提前教学；继续保留在 `core/EMBEDDED_SKILLS.md` 或后续模块。目标是必要知识不缺失，但也不提前囤积。Linux、Git、CMake/ament、YAML、log inspection 和 debugging method 均遵守此规则。

## Anti-Rabbit-Hole Rule

遇到一个旁支主题时依次执行：

1. 判断：不懂它是否会导致复制粘贴、无法排错、阻塞未来 1–2 个模块、遗漏第一份岗位高频问题，或无法解释端到端链路？任一为“是”，列入当前模块 Required Supporting Knowledge。
2. 只讲到 Minimum Sufficient Depth，并通过当前实践、观察或故障验证。
3. 只有完全跳过也不影响 CORE 时，才记录 `DLC_REF: <DLC_ID>` 并立即返回主线。

## DLC LOCK

只有学习者明确说“进入 <DLC_ID>”才正式展开 DLC。DLC LOCK 不能用于拒绝解释当前 CORE 必需的 Supporting Knowledge；也不能因为 DDS、数学、源码、GPU、测试或文档“很重要”就自动扩大深度。

## 诊断

先保存 baseline，描述 symptom，收集 CLI/log/graph/TF/controller state 等最小证据，判断 layer，只提出一个主要 hypothesis，验证后记录 root cause、fix 与 regression。控制变量，一次只改一个东西；不得伪造运行、测试或完成状态。

## Module Report 与完成状态

每个 CORE 标记 `Completed` 前必须：

1. 完成 practice；
2. 保存 real evidence；
3. 使用 `docs/templates/MODULE_REPORT.md` 创建或更新 `docs/modules/<MODULE_ID>/MODULE_REPORT.md`；
4. 完成模块 interview；
5. 更新 `LEARNING_STATUS.md`；
6. 检查 Git diff 并为已完成模块形成一次合理 commit。

报告必须包含 Goal/Boundary、真实证据、practice、fault、fix/regression、deliverables、CORE summary、DLC_REF backlog 与 interview result。缺一项保持 `In Progress`。

## Context

新对话必须读取索引、当前模块、`core/EMBEDDED_SKILLS.md`、所有 prerequisite reports、当前 module report（若存在）、状态和项目真实证据；不得依赖上一聊天记忆。

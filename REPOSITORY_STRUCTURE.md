# Repository Structure

~~~text
ros2_/
├── README.md
├── LEARNING_STATUS.md
├── AUDIT.md
├── core/
│   ├── CORE_INDEX.md
│   ├── APPLICATION_GATE.md
│   ├── ROLE_COMPETENCY_MATRIX.md
│   ├── EMBEDDED_SKILLS.md
│   └── modules/<CORE_ID>.md
├── dlc/
│   ├── README.md
│   ├── DLC_INDEX.md
│   └── modules/<DLC_ID>.md
├── migration/
│   └── MIGRATION_TABLE.md
├── prompts/
│   ├── CORE_TEACHING_PROMPT_TEMPLATE.md
│   ├── DLC_TEACHING_PROMPT_TEMPLATE.md
│   ├── TEACHING_PROTOCOL.md
│   └── MODULE_INTERVIEW_RULES.md
├── docker/
│   ├── Dockerfile
│   ├── compose.yaml
│   ├── entrypoint.sh
│   └── README.md
├── docs/
│   ├── ENVIRONMENT_MANIFEST.md
│   ├── MINIMUM_RESUME_EVIDENCE.md
│   ├── modules/README.md
│   ├── modules/<CORE_ID>/MODULE_REPORT.md
│   └── templates/
├── projects/
│   ├── PROJECTS.md
│   ├── project_a/
│   └── project_b/
└── src/                    # 正式学习中产生的 ROS packages
~~~

当前只创建课程、索引、报告规则和模板；运行证据、模块报告与代码必须在学习时真实产生，不预造。每个报告固定保存到 `docs/modules/<CORE_ID>/MODULE_REPORT.md`。

## V2 扩展结构（以本段为准）

- `core/MASTERY_AND_AI.md`：CORE 掌握深度与 AI 协作。
- `foundation/FOUNDATION_INDEX.md`、`foundation/modules/`：长期基础，独立任选。
- `research/RESEARCH_INDEX.md`、`research/modules/`：科研方向，独立任选。
- `prompts/FOUNDATION_TEACHING_PROMPT_TEMPLATE.md`、`prompts/RESEARCH_TEACHING_PROMPT_TEMPLATE.md`：独立教学入口。
- `docs/V2_REFACTOR.md`：迁移决策与验收边界。

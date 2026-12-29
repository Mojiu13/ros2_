# V3 · ROS 2 机械臂应用开发

**先学会让一台机器人按预期工作，再选岗位做针对性强化。** 从 ROS 和机器人零基础出发，用同一个工作区完成一个小型取放工位的到位检测。第一版只负责机械臂移到工位并确认结果，暂不涉及抓取。你会亲自判断一条“执行成功”的消息到底能证明什么。

## 直接续学

对已加载[本仓库课程入口](AGENTS.md)的助手说「继续学习 ROS」。在其他对话可用这句。

~~~text
读取 Mojiu13/ros2_ 的 main 分支 prompts/MASTER_CONTROL.md，继续学习 ROS。
~~~

[课程总控](prompts/MASTER_CONTROL.md)从本人上次停下的地方开始，按[实验与工具对照表](prompts/TEACHING_PROTOCOL.md)准备一项能验证当前问题的操作。只需做本人的判断与动手部分。机器预运行单独标记。

## 第一阶段 · 通用工程能力

1. 从 [E1 第一条消息](core/modules/E1.md) 开始，接着用 [R2](core/modules/R2.md) 连接 C++ 节点与 Python 工具。无需先投递、选公司或上语言课。
2. [M3](core/modules/M3.md) 看懂关节与坐标，[C4](core/modules/C4.md) 发轨迹并核对反馈。现在已有第一个可演示版本。想尽早试投或已有面邀，可以直接切到第二阶段，不影响继续学。
3. 默认继续完成 [P5 物理仿真](core/modules/P5.md) 和 [T6 可靠执行](core/modules/T6.md)，顺序可换。看 [项目契约](projects/CELL.md)、[测试计划](projects/TESTS.md) 和 [最小交付样式](projects/DELIVERY.md)。学会读真实输出、改关键逻辑、定位一次故障并证明修复。

## 第二阶段 · 求职强化

进入 [J0 岗位选择](core/modules/J0.md)，用 [首投、面试与录用路线](core/HIRING.md) 决定该投哪里、还缺什么。优先复用已有代码、测试和解释。**只选符合目标的一条强化方向**，有可信证据即可开始小批投递，按真实反馈补强。

- [A7 通用机械臂集成](core/modules/A7.md) 把同一任务迁到成熟多轴机械臂，补 MoveIt 2 规划与执行。
- [I8 因时机械手应用](core/modules/I8.md) 将同一套检查与反馈逻辑用于多指手，按 [第一份 JD 对照](docs/ROLE.md) 选择练习。第二份岗位只供远期参考。
- [D9 到岗交接](core/modules/D9.md) 接变更、回归、移交，贯穿录用沟通到入职初期。

## 使用仓库

- **开课**　复制 [第一课或续学提示词](prompts/START.md)。[当前进度](LEARNING_STATUS.md) 只存已核实记录和下一步。[教学协议](prompts/TEACHING_PROTOCOL.md) 按当前目标选择一项实验、可视化或排错练习。说「继续学习 ROS」时，教师主动准备入口，学习者做判断。机器预运行与本人进度分别记录。
- **查路径**　[模块依赖和投入估计](core/INDEX.md) · [独立选修](electives/INDEX.md) · [资料及招聘样本](docs/SOURCES.md)
- **查版本**　[改版与审计](AUDIT.md) · [原始任务文档](prompts/V3_CURRICULUM_REFACTOR.md) 保持原样供追溯。按后续要求先通用、后定向，日常教学以本页和索引为准。

默认使用 `main` 的 V3 课程。这里交付的是课程与项目规格，代码、实验结果和个人能力记录需要在实际学习中产生。

# 工作区项目 · 工位到位确认

**任务**　上层希望机械臂从待机位移到工位，确认到位后才允许下一步。先问目标坐标、容差、截止时间、谁能发命令、失联怎么办。没有现场需求时按下面教学假设演练，用自己的话写进项目设计。所有参数仅用于隔离软件环境，禁止直接发给设备。

## 用一套模型避免重复项目

- 以 base_link 为根，shoulder 在原点，elbow 沿上一连杆局部 x 轴偏移 0.30 m，末端固定 tool0 再沿局部 x 轴偏移 0.20 m。两活动轴均为局部 +z。例设肩范围 [-1.8,1.8] rad，肘范围 [-1.4,1.4] rad，速度上限均为 1 rad/s。模型、控制、配置三处核对，限速和位置检查仅为课程输入校验。
- 正运动学可直接画图相加。x = 0.30 cos(q1) + 0.20 cos(q1+q2)，y = 0.30 sin(q1) + 0.20 sin(q1+q2)。零位预期 (0.50,0)，(π/2,0) 预期 (0,0.50)，再试只改肘。这里是几何预测，实测另填。平面两轴无法任意指定三维点和朝向。
- 默认待机 [0,0]，工位 [0.5,-0.4]，单段 2 s。从新的起始状态算每轴位移除时长，超过限速拒绝。这个平均值仅为粗筛，无法保证插值峰值、加速度、碰撞或真机安全。首版仅使用给定的小范围、位置点、递增时间和已核对的空场景。

## 需求与详细接口

| ID | 约束 | 最小实现 | 验证 |
|---|---|---|---|
| REQ-1 目标合法 | 按名配对、一次校验整组，与配置一致 | R2 C++ 校验函数，M3 比对模型，启动遇冲突拒绝就绪 | TC-1–TC-3、TC-6 |
| REQ-2 可执行且可确认 | 受理、执行、到位分别观察 | C4 单一调用方经校验后发标准轨迹，核对结果和状态 | TC-1、TC-4 |
| REQ-3 失败可解释 | 不无限等待、不自动重发、不误报完成 | T6 有界状态机、故障原因与最近状态 | TC-4–TC-8 |
| REQ-4 不同环境可比较 | 只改变一个物理参数 | P5 使用同一模型派生的实验工装 | TC-9 |
| REQ-5 可维护 | 他人能重建、修改、回退 | D9 把版本、接口、复现、已知风险交接 | TC-10 |

~~~text
cell_tools (Python 测试/场景)
  ├─ /cell/check (CheckTarget 服务) → cell_guard (C++ 校验)
  └─ 通过后才发 FollowJointTrajectory 动作 → arm_controller
          ↑ goal response / feedback / result           ↓ position command
          │                                    ros2_control read/update/write
          │                                           ↕
          │                                   GenericSystem 或 Gazebo
          └─ /joint_states ← joint_state_broadcaster ← state interfaces
                    └─ robot_state_publisher + URDF → TF → RViz
~~~

1. `cell_interfaces/srv/CheckTarget` 请求 `string[] names`、`float64[] positions_rad`，响应 `bool ok`、`string reason`、`string[] ordered_names`、`float64[] ordered_rad`。数组非空等长、数值有限、名字唯一且集合精确，先配对再按配置重排，逐名检查闭区间。拒绝返回空输出和原因。R2 只查静态目标，速度和状态由 C4 客户端检查。服务是应用约定，直接发控制器可绕过，不能当安全联锁。
2. `/cell/guard` 的配置为 joint_names、lower_rad、upper_rad，缺失、重名、长度或上下界错误均启动失败。C4 再查展开 URDF 与控制器关节集、接口及命名空间。发现差异先定位哪个版本生效，拒绝发动作。
3. 动作端点建议 `/arm_controller/follow_joint_trajectory`，以实际发现为准。trajectory 中 joint_names 与每个点的 positions 同序，time_from_start 递增且为相对时间。目标不被接收时无正常执行结果。已接收仍需校验最终动作状态、控制器 error_code 及反馈。按名字取出 JointState 中所需关节，不能依赖固定下标。速度、力矩为空不代表测得零。
4. 教学判据先在 mock 上验证。请求前需新鲜起点。记录发送时 ROS 时间与本地单调时间，要求受理后更新、同一时钟域、采样戳晚于发送且严格递增。状态名缺失、重复、位置非有限、数组错长时无效。以 `max |实测位置−目标位置|` 为误差，新数据到达间隔与样本年龄均不超过 0.2 s。进入 VERIFY 后从零计数，要求动作结果成功且连续 3 个有效样本误差 ≤ 0.03 rad 才确认到位；任一超差重新计数，无效或陈旧数据中止确认。首版用 5 s 单调钟总截止。时钟回跳或采样超前先停止判定。仿真另核 /clock、use_sim_time 和实时倍率，暂停仿真不应无限挂住应用。
5. 单任务、单客户端。T6 把一次流程收敛为 CHECK → WAIT_SERVER → SENT → RUNNING → VERIFY → 单一终态。拒绝、失败、已取消、成功分开。超时可能实际仍在动作，记录 UNKNOWN 并阻止后续，取消获确认仍须核对最终状态。最终状态只提交一次，按目标句柄隔离迟到回调，保留迟到证据。无自动重试。测试替身与实际控制器分命名空间运行。

## 逐步交付

同一个工作区按需产生 cell_interfaces、cell_guard、cell_tools、cell_description、cell_bringup。E1 建环境，R2–C4 形成可复现版本，P5 换物理后端，T6 强化已有调用方。后续 A7 只替换描述、配置与目标来源，I8 增加一份关节表、耦合与手势，不要求两个都做。每次保留一个能回退的配置与 [真实证据](DELIVERY.md)。

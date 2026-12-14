# 资料边界与求职线索

核对日为 2026-12-14。前半用于查工程问题，后半供求职强化时选择。链接会更新，实施前核对本地版本和实际输出。

## 通用工程查证

- E1/R2　[Docker 挂载](https://docs.docker.com/engine/storage/bind-mounts/)、[Jazzy QoS](https://raw.githubusercontent.com/ros2/ros2_documentation/jazzy/source/Concepts/Intermediate/About-Quality-of-Service-Settings.rst)、[回调组与阻塞](https://raw.githubusercontent.com/ros2/ros2_documentation/jazzy/source/How-To-Guides/Using-callback-groups.rst) 用于区分文件持久化、通信兼容性与回调调度。ROS 1 存量对照看 [C++ 包迁移](https://raw.githubusercontent.com/ros2/ros2_documentation/jazzy/source/How-To-Guides/Migrating-from-ROS1/Migrating-CPP-Packages.rst)。
- M3　[JointState 定义](https://raw.githubusercontent.com/ros2/common_interfaces/jazzy/sensor_msgs/msg/JointState.msg) 和 [robot_state_publisher](https://raw.githubusercontent.com/ros/robot_state_publisher/jazzy/README.md) 用于核对采样时间、数组、固定与活动变换和 mimic。
- C4/T6　[模拟硬件](https://control.ros.org/jazzy/doc/ros2_control/hardware_interface/doc/mock_components_userdoc.html)、[控制器管理器](https://control.ros.org/jazzy/doc/ros2_control/controller_manager/doc/userdoc.html)、[轨迹控制器](https://control.ros.org/jazzy/doc/ros2_controllers/joint_trajectory_controller/doc/userdoc.html) 支持命令镜像与动作执行实验。以本地接口和配置核对结果码、容差、抢占行为。课程阈值属于教学设计。
- P5　[官方版本配对](https://gazebosim.org/docs/harmonic/ros_installation/) 支持 Ubuntu 24.04、Jazzy 与 Harmonic。参考 [gz_ros2_control](https://control.ros.org/jazzy/doc/gz_ros2_control/doc/index.html)、[模拟器关节状态系统](https://gazebosim.org/api/sim/8/classgz_1_1sim_1_1systems_1_1JointStatePublisher.html)、[Jazzy 桥接类型表](https://raw.githubusercontent.com/gazebosim/ros_gz/jazzy/ros_gz_bridge/README.md)。能桥接某消息不保证具体模型的惯性与接触有效。
- A7　[MoveIt RViz 示例](https://moveit.picknik.ai/main/doc/tutorials/quickstart_in_rviz/quickstart_in_rviz_tutorial.html) 为 main 文档，概念参考。[示例资源](https://github.com/moveit/moveit_resources) 只作候选，使用前核实已安装发行版、接口、依赖和各资产许可。本次未引入第三方代码或模型。

## 北京招聘样本

| 线索与时间 | 公开可见信息 | 可以据此做的决定 |
|---|---|---|
| 因时科技，目标职位发布日期未知 | [用户给的两份 JD](../prompts/V3_CURRICULUM_REFACTOR.md) 中第一份为定向依据。[北京 ROS 搜索页](https://www.zhipin.com/zhaopin/ba00b7ec153add300nB72t29Eg~~/) 的检索摘要曾出现相符职责与石景山、本科、1–3 年标签，重开动态页未复现该条。[公司聚合页](https://www.zhipin.com/zhaopin/afa62e868cbf99081nR_3t68FQ~~/) 和 [官网招聘](https://www.inspire-robots.com/about%20us/joinus/) 亦未确认此岗仍开放 | 不把聚合标签覆盖 JD 或推断仍在招。向招聘方确认招聘主体、渠道、资格与技术栈 |
| 北京昆仑行机器人科技，ROS2 机器人开发工程师，发布日期未知 | [同一北京列表](https://www.zhipin.com/zhaopin/ba00b7ec153add300nB72t29Eg~~/) 显示本科、经验不限，涉及移动机器人或机械臂框架、节点、模块和接口，详情页有访问验证 | 可迁移 R2 和应用分层。架构职责可能超出入门范围，先问独立负责程度 |
| 智科特机器人，北京昌平软件开发工程师，发布日期未知 | [北京列表](https://www.zhipin.com/zhaopin/ba00b7ec153add300nB72t29Eg~~/) 显示本科、经验不限，涉及移动机器人与机械臂设备调试、方案和跨部门配合 | 备选现场集成，确认是否实际开发 ROS、真机和出差占比 |
| 灵心巧手，[南开就业网，2026-10-09](https://career.nankai.edu.cn/correcruit/content/id/119574.html) | 2027 届多岗位校招含 ROS 工程师，地区含北京、上海、广东，学历列表覆盖本科至博士 | 仅符合届别时查 [具体渠道](https://www.linkerbot.cn/about/join/)，不能据汇总页推断北京 ROS 单岗学历或技能 |
| 北京德塔源创，[南开就业网，2026-08-19](https://career.nankai.edu.cn/correcruit/content/id/116809.html) | 北京运动控制岗，列 Linux、C++/Python、ROS、末端联调和真机调试，亦涉及深入控制 | 作为相邻岗位边界。保留联调与排错，不把其力控算法转成应用岗通用门槛 |

样本少，列表会滚动，发布日期和爬取日期分开。未统计市场频率、薪资、面试流程或录用概率。“经验不限”无法单独证明适合新人。优先练模型、代码阅读、故障与测试，是从岗位任务反推的判断。

## I8 专用资料与一道可复核的审查题

[因时 RH56E2 产品页](https://www.inspire-robots.com/dexterous%20hands/rh56dftp-series/) 列左右手、6 自由度、12 关节、6 力传感器、5–17 个触觉传感器、Modbus TCP 与 CAN、可选 RS485。[通用 FAQ](https://www.inspire-robots.com/support/FAQ/dexterous%20hands/) 提及 ROS 插件，部分接口与供电描述不同，不能跨型号套用，更不能推断团队 ROS 版本。查 [下载中心](https://www.inspire-robots.com/support/download/dexterous%20hands/) 具体手册、版本、驱动和模型许可，通信概念参考 [Modbus 组织规范](https://www.modbus.org/modbus-specifications)。不据营销页设定实机参数。

[Renesas RDK 参考版本](https://github.com/renesas-rdk/inspire_rh56e2_hand/tree/0a6f864aff208c2d7609da38d7d7c7f0101f6bb3) 来自第三方 main。静态核对 README、描述包清单、右手宏、控制器 YAML 与插件选择。README 与描述包声明 Apache-2.0，不能据此推定所有网格来源与再分发权限。本课程只引用，未安装、运行或复用其资产。其 Jazzy 串口方案涉及 Xacro、ros2_control、ros2_controllers 等，默认 use_mock_hardware 为 false。不能照抄启动或假设支持 Gazebo，更不能把它当因时内部实现。

**审查练习**　对照 [右手宏](https://github.com/renesas-rdk/inspire_rh56e2_hand/blob/0a6f864aff208c2d7609da38d7d7c7f0101f6bb3/inspire_rh56e2_hand_description/urdf/inspire_hand_e2_right_macro.xacro) 与 [六轴名单](https://github.com/renesas-rdk/inspire_rh56e2_hand/blob/0a6f864aff208c2d7609da38d7d7c7f0101f6bb3/inspire_rh56e2_hand_bringup/config/inspire_rh56e2_hand_joint_trajectory_controller.yaml)。只按宏里的线性关系，食指近端上限 1.4381 乘 1.0843 得 1.55933183 rad，大于从动上限 1.476374 rad。若两者同时约束，近端上界还应受 1.476374 / 1.0843 ≈ 1.36159 rad 限制。请查控制器或适配层是否另有限制。这是静态边界问题，不代表实际设备越界或某软件已经运行失败。

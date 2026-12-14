# 一次搭建的环境配方

这是 E1 的生成和验收规格。当前仓库尚未提供经验证的开发镜像。让 AI 先核对本机和 [发行版资料](../docs/SOURCES.md)，再在学习工作区生成以下文件。已有合格配置就做最小差异。

| 产物 | 设计约束 | 看什么才算生效 |
|---|---|---|
| docker/Dockerfile | Ubuntu 24.04 / ROS 2 Jazzy 官方基础镜像，固定可拉取的 digest。构建时安装系统依赖，核对 apt 候选、安装估算与 Docker 数据分区容量 | 构建日志、镜像 ID、容器内软件包版本和实际命令 |
| docker/compose.yaml | 单服务 dev，非 root，按宿主 UID/GID 处理已有用户冲突，工作区挂到 /ws，有可写 HOME。同一实例多终端，不挂设备或 Docker socket，不给特权 | 两侧文件散列、属主和权限一致，重建实例仍可用 |
| docker/entrypoint.sh | 加载 Jazzy 基础环境再执行命令。另开 shell 也显式加载，构建成功才加载本工作区 install/setup.bash | 新 shell 查 ROS_DISTRO、ros2 pkg prefix，确认用到预期路径 |
| 项目 README 环境段 | 记录宿主与容器版本、图形方式、依赖清单、重建命令、验证日期及局限 | 从干净目录照做，构建、启动、观察、结束可重复 |

**一次覆盖范围**　让 AI 提供一个 Compose 服务和可分层构建的同一镜像。核实 Git、编译工具、CMake、colcon、rosdep、ament、rclcpp/rclpy、rosidl、sensor_msgs、launch_ros、Xacro、URDF 检查工具、joint_state_publisher、robot_state_publisher、tf2_ros、RViz2、测试工具、ros2_control、ros2_controllers、controller_manager、gz_ros2_control 及 Jazzy 配套的 Gazebo Harmonic、ros_gz_sim、ros_gz_bridge。包名和依赖以仓库元数据、rosdep 和 apt 实查为准。默认构建完整主线层。如磁盘与包版本允许，同时加入 MoveIt 2 和示例臂配置，避免后续重装。专用 SDK 不在默认依赖内。

**实际受限才拆**　先核对 `docker info` 的数据目录所在盘和构建缓存。容量不足、依赖冲突或图形失败时记录测量或报错，沿用相同底层先跑无图形通信、模型展开和 TF，后补同源仿真层或已有兼容的宿主可视化环境。GUI 按实际 X11/Wayland 会话使用最小授权，不全局放开显示。核显先关闭无关窗口，限制构建并发，Gazebo 走无 GUI 的服务器，避免渲染传感器。仍不足可用授权实验室主机复跑同一模型。未跑 RViz 或物理的部分保持待验证。

**复验**　按上述约定在项目根目录用 `docker compose -f docker/compose.yaml config` 核对展开后的路径，再 build、up 和 exec 进入 dev。临时实例更换前先核对未挂载改动，不能误删原工作区。E1 用 CLI 消息验证实例，R2 用实际包检查构建与复跑，M3 查显示，C4 查控制器，P5 查仿真服务器。只在环境变化时更新版本记录。

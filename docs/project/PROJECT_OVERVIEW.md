# B2 二次开发项目总览

## 当前已确认基础信息

- 机器人平台：宇树 B2 四足机器人
- 工控机：NVIDIA RTX 4070
- 雷达：
  - Livox MID360
  - RoboSense Airy
- 相机：ZED 深度相机，全部相机均为 ZED 系列
- 网络：无线 WiFi 局域网通信
- ROS 版本：ROS1 Noetic
- 宇树 SDK 版本：待确认，当前后置

## 当前阶段判断

当前阶段不先做 B2 本体 SDK 和运动控制。用户担心腿足机器人运动后可能失控乱撞导致损坏，因此本体 SDK、`/cmd_vel`、导航闭环全部后置。

现阶段优先做“上层传感器驱动和数据链路验证”，先从雷达开始：

1. MID360 官方驱动跑通。
2. Airy 官方驱动跑通。
3. 能在 ROS1 Noetic 中看到稳定点云数据。
4. 记录话题名、frame_id、频率、配置和启动命令。
5. 后续再接 ZED。

## 官方资料初步判断

- B2 本体后续可参考宇树官方 `unitree_sdk2`。
- `unitree_sdk2` 仓库中已有 B2 示例目录：`example/b2/`。
- B2 示例包括：
  - `b2_sport_client.cpp`：高层运动控制示例，运行参数需要传入网络接口名。
  - `b2_stand_example.cpp`：低层站立示例，代码提示运行前需要确认机器人趴在地上，风险更高，不能作为第一条实机验证命令。
- 宇树官方 ROS2 资料明确说明 SDK2 支持 Go2、B2、H1，并基于 CycloneDDS；ROS2 可直接使用消息通信和控制。
- 当前 ROS1 Noetic 方案仍需要后续自建 B2 ROS1 封装层，但这不是当前第一阶段任务。

参考入口：

- https://github.com/unitreerobotics/unitree_sdk2
- https://github.com/unitreerobotics/unitree_sdk2/tree/main/example/b2
- https://github.com/unitreerobotics/unitree_ros2
- https://github.com/unitreerobotics/unitree_ros_to_real

## 当前第一阶段目标

第一阶段只做两个雷达的数据链路，不做机器人运动控制，不做 SLAM，不做导航，不做外参精标定。

完成标准：

- MID360 官方驱动可以启动。
- MID360 点云话题稳定输出。
- 如果 MID360 IMU 可用，IMU 话题稳定输出。
- Airy 官方驱动可以启动。
- Airy 点云话题稳定输出。
- 能用 `rostopic list`、`rostopic hz`、`rostopic echo -n 1 <topic>/header` 验证数据。
- 能在 RViz 中看到至少一个雷达点云。
- 记录驱动仓库、commit、编译命令、启动命令、配置文件、话题名、frame_id、频率和问题。

## 参考工程 `F:\legged_robot.zip` 阅读记录

该压缩包不是单一驱动示例，而是一个完整 ROS1 Noetic 系统集成工程。可参考其工程组织方式，但不能直接照搬到 B2。

主要结构：

- `legged_ws/src/legged`：核心机器人系统包，包含机器人驱动、硬件 bringup、定位、导航、任务管理。
- `legged_ws/src/legged_msgs`：自定义消息和服务，统一定义机器人状态、控制服务、导航状态、任务状态等接口。
- `legged_ws/src/rslidar_sdk`：RoboSense 雷达 ROS 驱动。
- `legged_ws/src/lidar_slam_3d`：MID360 等雷达建图/定位配置和节点。
- `zed_ws/src/zed-ros-wrapper`：ZED ROS1 驱动。
- `cartographer_ws`、`g2o`、`point_lio`、`navigation`：SLAM、优化、定位和导航相关依赖。

可迁移思路：

1. 用独立 `msgs` 包定义稳定接口，避免驱动包和上层任务互相耦合。
2. 用一个核心机器人包管理驱动节点、bringup、基础硬件、定位导航入口。
3. 机器人本体驱动节点只做本体通信、状态读取、模式切换、速度控制和安全边界。
4. 传感器驱动独立放置，启动文件中只组合它们。
5. 外参 TF 可以先放在 bringup 的静态 TF 中，当前先用粗略占位，后续标定后再替换。
6. `launch` 层按 hardwares、modules、apps 分层，便于逐步启动和排查。

不应照搬的部分：

- 旧工程的机器人 UDP 私有协议、IP、端口和状态码不适用于 B2。
- Orbbec、RTK、温度相机、气体传感器、语音、巡检客户端等不是当前第一阶段必需内容。
- 旧工程的完整依赖过重，当前 B2 项目应先保持最小可运行闭环。

建议 B2 仿写方向：

- `b2_msgs`：定义 B2 状态和服务接口。
- `b2_driver`：后续封装 Unitree SDK2，订阅 `/cmd_vel`，发布状态，提供站立、趴下、模式、急停等服务。
- `b2_bringup`：组合本体驱动、MID360、RoboSense Airy、ZED、静态 TF。
- `b2_sensors`：当前优先包，放传感器启动与话题规范。
- `b2_navigation`：后续再接 SLAM、定位、导航和巡检。

## 2026-06-03 工程化路线更新

后续 `b2_ws` 优先按 `docs/superpowers/plans/2026-06-03-b2-ws-engineering-roadmap.md` 推进。该路线图不是冻结架构，而是当前执行依据；每次实机验证发现新问题时，应先更新状态和路线判断，再做文件迁移或代码实现。

新的目标结构更细，避免把所有内容塞进 `b2_sensors` 或单个核心包：

- `b2_description`：URDF、frame 命名、粗略静态 TF，精确外参后置。
- `b2_tools`：雷达路由检查/应用、ROS 图检查、bag 录制、ZED 进程清理等运维脚本。
- `b2_perception`：点云滤波、ROI、障碍物 marker 等 C++ 感知节点。
- `b2_slam`：`point_lio` 或 `lidar_slam_3d` 的 B2 包装配置，先 MID360 单雷达。
- `b2_safety`：后续 `/cmd_vel` 安全门、限速、超时停车、急停优先级。
- `b2_tasks`：巡检任务层，必须在导航和安全门稳定后再做。

当前执行顺序：

1. 保持现有 `b2_sensors` 可运行入口不动。
2. 继续完成 ZED 三台相机的物理角色和序列号确认。
3. 如雷达路由重启后阻塞测试，先把路由检查/应用脚本化。
4. ZED 和雷达稳定后，再创建 `b2_bringup` 和 `b2_description`。
5. 感知、SLAM、导航、Unitree SDK2、本体运动控制全部按安全边界逐步后置。

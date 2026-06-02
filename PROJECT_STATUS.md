# B2 项目当前状态

更新时间：2026-05-29

## 当前阶段

项目当前处于“上层传感器驱动验证阶段”。当前不先做 B2 本体 SDK 和运动控制，避免腿足机器人失控、碰撞或损坏。

当前第一目标是先跑通雷达数据链路：

1. Livox MID360 官方驱动跑通并看到数据。
2. RoboSense Airy 官方驱动跑通并看到数据。
3. 后续再处理 ZED 深度相机。
4. 外参标定、SLAM、导航、B2 本体运动控制全部后置。

## 已确认事实

- 目标机器人：宇树 B2 四足机器人
- 工控机：RTX 4070
- ROS 版本：ROS1 Noetic
- 网络：WiFi 局域网
- 雷达：
  - Livox MID360
  - RoboSense Airy
- 相机：ZED 深度相机
- 当前策略：先做上层传感器驱动，先雷达，不让 B2 腿足运动
- 传感器外参标定：后续再完善，当前只预留 TF/config 位置

## 已完成工作

- 读取旧交接文档，确认其中阶段规划是 GPT 第一版，不直接作为当前实施依据。
- 查询官方资料，确认 B2 本体控制可参考 `unitree_sdk2`，但当前暂不优先做本体 SDK。
- 阅读 `F:\legged_robot.zip` 参考工程结构。
- 提炼旧工程可迁移思路：`msgs` 包、核心驱动包、bringup、传感器包、导航包、任务包分层。
- 编写完整实施计划。
- 建立项目交接文档入口和持续进度更新规则。
- 2026-05-29 调整当前推进路线：优先完成 MID360 和 Airy 雷达官方驱动的数据流验证。
- 2026-05-29 读取 `legged_robot.zip` 参考工程关键代码，形成对齐记录 `docs/reference_legged_robot_alignment.md`。
- 2026-06-01 **Airy 驱动数据流验证完成**：排查双网卡路由问题（同 MID360），修复 frame_id 字段位置（`driver.frame_id` → `ros.ros_frame_id`），`/b2/sensors/airy/points` 话题 10 Hz 稳定，frame_id=`airy_link`。新增 `b2_sensors/rviz/airy.rviz`。
- 2026-05-29 创建实现工作空间 `b2_ws`，当前仅包含传感器驱动包 `b2_sensors`。
- 2026-05-29 拉取 MID360 官方驱动 `livox_ros_driver2` 和 RoboSense 官方驱动 `rslidar_sdk` 到 `b2_ws/src/third_party/`。
- 2026-05-29 创建雷达数据链路测试 launch 和轻量话题检查节点，结构向旧工程 `launch/hardwares/` 对齐。

## 当前文件清单

- `README.md`：项目入口说明。
- `AGENTS.md`：项目工作规则和进度更新要求。
- `PROJECT_STATUS.md`：当前状态快照。
- `PROJECT_OVERVIEW.md`：项目总览和参考工程结论。
- `docs/progress_log.md`：持续推进日志。
- `docs/reference_legged_robot_alignment.md`：旧狗 ROS1 工程代码阅读和 B2 对齐记录。
- `docs/troubleshooting.md`：故障排查记录，已收录 MID360 双网卡路由问题排查过程。
- `docs/superpowers/plans/2026-05-18-b2-ros1-driver-plan.md`：完整实施计划。
- `宇树B2四足机器人二次开发项目交接总结.docx`：旧 GPT 初版交接文档，仅作背景参考。
- `b2_ws/`：后续工程实现工作空间，当前只做传感器驱动。

## 当前第一阶段目标

第一阶段只做雷达传感器数据链路，不做机器人运动控制。

验收标准：

- [x] MID360 官方驱动可以启动。
- [x] MID360 点云话题稳定输出（`/livox/lidar`，20 Hz）。
- [x] 如果 MID360 IMU 可用，IMU 话题稳定输出（`/livox/imu`，200 Hz）。
- [x] Airy 官方驱动可以启动。
- [x] Airy 点云话题稳定输出（`/b2/sensors/airy/points`，10 Hz，frame_id=`airy_link`）。
- [x] 能用 `rostopic list`、`rostopic hz`、`rostopic echo -n 1 <topic>/header` 验证数据。
- [x] 能用 `b2_sensors` 的测试 launch 自动检查基础话题是否有消息。
- [x] 能在 RViz 中看到两个雷达点云。
- [x] 记录驱动仓库、commit、启动命令、配置文件、话题名、frame_id、频率和问题。

**第一阶段传感器数据链路验证已完成。** 下一步：ZED 深度相机驱动验证，或持久化雷达路由配置。

## 2026-06-02 当前编译状态

- B2 NUC 上 `b2_ws` 全工作空间编译已通过。
- 已解决初始化和编译阻塞：`b2_ws/src` 缺失、RoboSense `package.xml` 空文件、ZED symlink 重复包、Livox ROS2 分支误选、Livox SDK enum 不匹配。
- 当前推荐入口脚本：`~/init_b2_ws.sh`。
- 当前清理脚本：`~/clean_b2_ws.sh`。
- 下一步进入 ZED 单相机实机话题验证，先跑 `zed_front_up_test.launch`，不要同时启动三台相机。

## 当前实现工作空间

```text
b2_ws/
  src/
    b2_sensors/
      launch/
        mid360.launch
        airy.launch
        hardwares/
          mid360_test.launch
          airy_test.launch
          radar_bringup_test.launch
      config/
        mid360_config.json
        airy_config.yaml
      docs/
        sensor_topics.md
      scripts/
        radar_topic_check.py
        check_sensor_topics.sh
    third_party/
      livox_ros_driver2/
      rslidar_sdk/
```

## 推荐执行顺序

1. 记录当前工控机环境：Ubuntu、ROS、网卡、GPU、USB/网口设备。
2. 将 `b2_ws` 放到 B2 工控机作为工程工作空间。
3. 替换 `b2_sensors/config/mid360_config.json` 中的真实 PC IP 和 MID360 IP。
4. 构建并启动 MID360 测试 launch。
5. 记录 MID360 的 ROS 话题、frame_id、频率和启动命令。
6. 确认 Airy 的端口和网络配置。
7. 构建并启动 Airy 测试 launch。
8. 记录 Airy 的 ROS 话题、frame_id、频率和启动命令。
9. 只做粗略 TF 占位，不做精确外参标定。
10. 再考虑 ZED 深度相机。

## 当前阻塞

- MID360 和 Airy 的强制路由均为临时配置（`ip route replace`），工控机重启后失效，需要持久化方案。
- 用户提到“三个雷达”，但当前记录只有 MID360 和 Airy 两个雷达；第三个雷达型号待确认。

## 当前不要做

- 不要先跑 B2 SDK 运动示例。
- 不要发布 `/cmd_vel`。
- 不要让 B2 腿足运动。
- 不要直接写完整导航。
- 不要先做 SLAM。
- 不要先做外参精标定。
- 不要同时启动所有传感器，先一个一个跑通。

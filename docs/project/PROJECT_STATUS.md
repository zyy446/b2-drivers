# B2 项目当前状态

更新时间：2026-06-05

## 当前阶段

项目当前处于“上层传感器驱动验证 + `b2_ws` 工程化规划落地阶段”。当前不先做 B2 本体 SDK 和运动控制，避免腿足机器人失控、碰撞或损坏。

当前已经完成雷达数据链路验证，继续推进 ZED 多相机数据流验证，并按新路线图逐步整理工程结构。最新 ZED 阻塞点是 USB 连接质量：`ZED_Diagnostic -c` 报告当前可打开的 ZED 2i 处于 USB 2.0 连接，`lsusb -t` 进一步确认只有一台 ZED 在 5000M USB3 路径，另外两台在 480M USB2 hub 路径。由于当前工装已经固定，暂时不以拆机换 USB 口识别序列号作为下一步；rear 保持 USB3 正常基线，front-up/front-down 单独降分辨率/FPS 跑低带宽冒烟数据流。

1. Livox MID360 官方驱动已跑通并看到数据。
2. RoboSense Airy 官方驱动已跑通并看到数据。
3. ZED 先用低带宽参数尝试三台同时打开数据流，再继续确认前上、前下序列号和物理角色。
4. 后续按 `docs/superpowers/plans/2026-06-03-b2-ws-engineering-roadmap.md` 增量创建 `b2_tools`、`b2_bringup`、`b2_description` 等包。
5. 外参标定、SLAM、导航、B2 本体运动控制全部后置。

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
- 2026-05-29 读取 `legged_robot.zip` 参考工程关键代码，形成对齐记录 `docs/project/reference_legged_robot_alignment.md`。
- 2026-06-01 **Airy 驱动数据流验证完成**：排查双网卡路由问题（同 MID360），修复 frame_id 字段位置（`driver.frame_id` → `ros.ros_frame_id`），`/b2/sensors/airy/points` 话题 10 Hz 稳定，frame_id=`airy_link`。新增 `b2_sensors/rviz/airy.rviz`。
- 2026-05-29 创建实现工作空间 `b2_ws`，当前仅包含传感器驱动包 `b2_sensors`。
- 2026-05-29 拉取 MID360 官方驱动 `livox_ros_driver2` 和 RoboSense 官方驱动 `rslidar_sdk` 到 `b2_ws/src/third_party/`。
- 2026-05-29 创建雷达数据链路测试 launch 和轻量话题检查节点，结构向旧工程 `launch/hardwares/` 对齐。
- 2026-06-03 重新阅读 `legged_robot.zip` 目录组织和当前 `b2_ws`，新增当前执行路线图 `docs/superpowers/plans/2026-06-03-b2-ws-engineering-roadmap.md`。后续先按该路线图推进，且计划可随实机问题实时调整。
- 2026-06-03 ZED Diagnostic 命令行诊断显示 Camera Test 和 Devices Diagnostic 失败，关键错误为 `USB 2.0 connection detected` 和 `Specific resolutions are not available`。`lsusb -t` 已确认只有一台 ZED 在 5000M USB3 路径，另外两台在 480M USB2 hub 路径。由于当前工装已经固定，下一步先只把 front-up/front-down 降为 `VGA`、`15 fps`、ROS 发布 `5 Hz`、点云 `2 Hz`，rear 保持 common 正常基线。
- 2026-06-05 **ZED USB2 硬阻断确认**：NUC 重启后 rear 的 `ZED_Explorer --all` 恢复检测（UVC `-71` 错误清除）。用已知 front 候选序列号 `35616220` 和 `34648604` 分别测试，ZED SDK v4.2.5 均返回 `CAMERA NOT DETECTED`，即使降低分辨率/FPS 也无效。结论：ZED 2i 深度模式必须 USB3 链路，USB2（480M）无法打开。NUC 只有一个 USB3 口，多 ZED 需要带供电的 USB3 hub 或主板排针扩展。
- 2026-06-05 **修复 launch 参数转发 bug**：`zed_front_up_test.launch` / `zed_front_down_test.launch` / `zed_rear_test.launch` 及其 `hardwares/` 中间层未声明和转发 `zed_serial_number` 参数，导致命令行传参被丢弃。已修复六处文件，现在 `roslaunch b2_sensors zed_front_up_test.launch zed_serial_number:=...` 可以正确传递序列号。

## 当前文件清单

- `README.md`：项目入口说明。
- `AGENTS.md`：项目工作规则和进度更新要求。
- `docs/project/PROJECT_STATUS.md`：当前状态快照。
- `docs/project/PROJECT_OVERVIEW.md`：项目总览和参考工程结论。
- `docs/project/progress_log.md`：持续推进日志。
- `docs/project/network_inventory.md`：网络、网卡、设备 IP 记录。
- `docs/project/reference_legged_robot_alignment.md`：旧狗 ROS1 工程代码阅读和 B2 对齐记录。
- `docs/project/troubleshooting.md`：故障排查记录，已收录 MID360 双网卡路由问题排查过程。
- `docs/superpowers/plans/2026-06-03-b2-ws-engineering-roadmap.md`：当前 `b2_ws` 工程化路线图，作为后续优先执行依据。
- `docs/superpowers/plans/2026-05-18-b2-ros1-driver-plan.md`：早期完整实施计划，保留作历史基线，按当前路线图选择性参考。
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

**第一阶段雷达传感器数据链路验证已完成。** 下一步：ZED 深度相机角色确认和话题验证；如果雷达路由在重启后阻塞测试，则先做路由检查/应用脚本。

## 2026-06-02 当前编译状态

- B2 NUC 上 `b2_ws` 全工作空间编译已通过。
- 已解决初始化和编译阻塞：`b2_ws/src` 缺失、RoboSense `package.xml` 空文件、ZED symlink 重复包、Livox ROS2 分支误选、Livox SDK enum 不匹配。
- 当前推荐入口脚本：`~/init_b2_ws.sh`。
- 当前清理脚本：`~/clean_b2_ws.sh`。
- 下一步进入 ZED 单相机实机话题验证，先跑 `zed_front_up_test.launch`，不要同时启动三台相机。
- `zed_front_up` 单相机实机验证曾通过：ZED 2i S/N `32046726`，图像/深度/点云/IMU 话题已发布，点云约 `9.871 Hz`。后续视觉检查确认该序列号实际属于 `rear`。
- 当前 ZED 阻塞：`lsusb` 能看到三台 ZED 2i 的 USB 设备接口，但 `ZED_Explorer` 下拉只显示一台；`ZED_Diagnostic -c` 进一步确认当前 SDK 可打开设备处于 USB 2.0 模式。`lsusb -t` 已完成，下一步按固定工装条件先跑低带宽三机冒烟测试，不再把拆机逐台换口识别序列号作为当前前置条件。
- 最新 `lsusb -t` 已确认 USB 拓扑：Bus 02 是 20000M root hub，其中一台 ZED 以 5000M 连接；Bus 01 是 480M root hub，另外两台 ZED 分别挂在 480M hub 后面。因此 Explorer 只能稳定显示一台是合理结果。由于工装已经固定，当前实施顺序调整为：先降低 ZED 分辨率和发布频率，尝试三台同时打开数据流；如果 SDK 仍拒绝 USB2 相机，再回到硬件拓扑或外置 USB3 控制器方案。
- 最新 `zed_front_up_test.launch` 在低带宽 front 配置下仍然反复输出 `LIVE CAMERA with ID 0` 和 `CAMERA NOT DETECTED`。这说明 `serial_number=0` 自动选择没有成功打开可用相机；该 launch 不是序列号扫描工具，不能在 SDK open 失败时读取前方 ZED 序列号。
- 最新 `zed_rear_test.launch` 按已知序列号 `32046726` 打开时也输出 `LIVE CAMERA with SN 32046726` 后 `CAMERA NOT DETECTED`。本地 launch/config 已确认 rear 序列号参数传递正确，因此当前问题更像 ZED SDK/USB 设备占用、枚举状态或 USB 拓扑状态异常，而不是 ROS 参数未生效。
- 停掉 ZED/ROS 残留进程后，`ps aux | grep -Ei "zed|ZED"` 已无占用进程；`lsusb -t` 仍显示一台 ZED 在 Bus 02 `5000M`，两台在 Bus 01 `480M`；但 `/usr/local/zed/tools/ZED_Explorer --all` 输出 `No ZED detected`，同时 `dmesg` 持续出现 `uvcvideo 2-3:1.1: Non-zero status (-71) in video completion handler.` 当前根因收敛到 USB3 路径本身的协议/链路/供电/枚举异常，ROS 层无法绕过。
- 最新 `dmesg` 已从 ZED HID 接口读到两个额外序列号：`35616220` 和 `34648604`。它们分别出现在 Bus 01 的 USB2 hub 路径 `1-5.2` 和 `1-6.2`，很可能就是 front-up/front-down 两台相机，但物理角色仍需后续画面或线束映射确认。
- `/sys/bus/usb/devices` 已进一步确认三台 ZED 的当前 USB 关系：`2-3` 是 `5000M` 视频接口，配套 HID 序列号很可能是 `1-3.2=32046726`；`1-5.1/1-5.2` 对应 USB2 相机候选 `35616220`；`1-6.1/1-6.2` 对应 USB2 相机候选 `34648604`。其中 front-up/front-down 的物理角色仍未区分。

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

## 目标工程结构方向

后续 `b2_ws` 不一次性重构，而是按路线图逐步增长为：

```text
b2_ws/src/
  b2_msgs/
  b2_description/
  b2_sensors/
  b2_bringup/
  b2_tools/
  b2_perception/
  b2_slam/
  b2_navigation/
  b2_driver/
  b2_safety/
  b2_tasks/
  third_party/
```

当前只把 `b2_sensors` 作为已验证传感器入口保留下来。新增包必须服务于当前阶段的验收，不提前创建空壳工程。

## 推荐执行顺序

1. 保持当前 `b2_sensors` 入口不动，避免破坏已跑通的雷达和 ZED 单机验证路径。
2. 在当前固定工装下，先用 front-up/front-down 低带宽配置跑三台冒烟数据流：front 为 `VGA`、`15 fps`、ROS 发布 `5 Hz`、点云 `2 Hz`；rear 保持 USB3 正常基线。
3. 按后置摄像头序列号 `32046726` 固定 rear，front-up/front-down 暂时使用 `serial_number:=0` 做最小验证。
4. 如果三台能同时打开，再记录每个 namespace 的图像/深度/点云话题、实际频率和画面方向。
5. 如果 SDK 仍只能打开一台或两个 front 节点抢同一台相机，再回到 USB3 拓扑、外置 USB3 控制器、或其他 SDK 级序列号识别方案。
6. 每确认一台 ZED，就更新对应配置、launch 和 `b2_sensors/docs/sensor_topics.md`。
7. 如果雷达路由重启后丢失并阻塞测试，按路线图 Stage 2 创建 `b2_tools` 路由检查/应用脚本。
8. ZED 角色稳定后，再创建 `b2_bringup` 和 `b2_description`，只组合已经验证的传感器与粗略 TF。

## 当前阻塞

- MID360 和 Airy 的强制路由均为临时配置（`ip route replace`），工控机重启后失效，需要持久化方案。
- 用户提到"三个雷达"，但当前记录只有 MID360 和 Airy 两个雷达；第三个雷达型号待确认。
- **ZED 多相机阻塞**：NUC 只有一个 USB3.0 接口，两台 front ZED 处于 USB2（480M）hub 路径，ZED SDK v4.2.5 拒绝在 USB2 上打开深度相机（降低分辨率/FPS 无效）。解决方案：加带供电的 USB3 hub 或使用主板 USB3 排针扩展口。三台 ZED 序列号已记录（rear=`32046726`，front 候选=`35616220`/`34648604`），front-up / front-down 物理角色映射待硬件就绪后用视觉确认。
- `serial_number: 0` 只表示让 ZED SDK 自动打开一个 live camera，不等于枚举所有相机；在多 ZED 且两台处于 USB2 hub 路径时，该方式不能可靠识别 front-up/front-down 序列号。

## 当前不要做

- 不要先跑 B2 SDK 运动示例。
- 不要发布 `/cmd_vel`。
- 不要让 B2 腿足运动。
- 不要直接写完整导航。
- 不要先做 SLAM。
- 不要先做外参精标定。
- 不要同时启动所有传感器，先一个一个跑通。
- 不要把 `b2_sensors` 改成大而全的核心包；算法、bringup、工具、安全门和本体驱动后续拆包实现。

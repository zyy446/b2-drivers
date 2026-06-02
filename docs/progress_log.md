# 项目推进日志

## 2026-05-18

### 做了什么

- 读取 `宇树B2四足机器人二次开发项目交接总结.docx`，确认其为第一版 GPT 规划。
- 记录用户补充的真实基础信息：
  - RTX 4070 工控机
  - Livox MID360
  - RoboSense Airy
  - ZED 深度相机
  - WiFi 局域网
  - ROS1 Noetic
- 查询 Unitree 官方资料，确认 B2 优先参考 `unitree_sdk2`。
- 阅读 `F:\legged_robot.zip` 参考工程，识别其 ROS1 工程分层。
- 形成 B2 项目建议包结构：
  - `b2_msgs`
  - `b2_driver`
  - `b2_bringup`
  - `b2_sensors`
  - `b2_navigation`
  - `b2_tasks`
- 编写完整实施计划。
- 打包项目规则和进度入口文件，方便未来在其他设备继续工作。

### 得到的结论

- 当前不按旧 `.docx` 的多阶段表推进。
- 第一优先级是验证 Unitree SDK2 与 B2 的通信。
- ROS1 Noetic 方案需要自建 SDK2 到 ROS1 的封装层。
- 旧 `legged_robot.zip` 适合学习工程组织，不适合照搬机器人通信协议。
- 外参标定可以后置，当前只预留 TF 和配置位置。

### 修改/新增文件

- `README.md`
- `AGENTS.md`
- `PROJECT_STATUS.md`
- `PROJECT_OVERVIEW.md`
- `docs/progress_log.md`
- `docs/superpowers/plans/2026-05-18-b2-ros1-driver-plan.md`

### 下一步

在真实 B2 工控机上执行：

1. 记录 Ubuntu/ROS/网络接口/B2 IP 等真实信息。
2. 克隆 `unitree_sdk2`。
3. 编译 SDK2 示例。
4. 记录 SDK2 commit。
5. 验证 SDK2 能否通过 WiFi 局域网连接 B2。

### 风险或阻塞

- WiFi 局域网可能不支持 SDK2 所需通信或发现机制，必要时改用有线网络。
- B2 SDK2 版本未固定，后续必须以实机验证结果为准。

## 2026-05-29

### 做了什么

- 用户明确调整当前项目推进顺序：暂时不先做 B2 本体 SDK 和运动控制。
- 当前优先级改为先做上层传感器驱动。
- 第一阶段从雷达开始，先跑通 MID360 和 RoboSense Airy 的官方驱动数据链路。
- ZED 深度相机放在雷达之后。
- 外参标定、SLAM、导航、本体运动控制全部后置。

### 得到的结论

- 当前阶段的核心目标不是让 B2 动起来，而是先确认传感器数据能稳定进入 ROS1 Noetic。
- 雷达数据链路跑通的标准是能看到点云话题、稳定频率、正确 header/frame_id，并能在 RViz 中显示。
- 本体 SDK 和 `/cmd_vel` 控制仍需保留在后续计划中，但不是当前第一阶段。

### 修改/新增文件

- `PROJECT_STATUS.md`
- `docs/progress_log.md`

### 下一步

在 B2 工控机上按顺序执行：

1. 记录系统环境和设备连接情况。
2. 拉取并编译 Livox MID360 官方 ROS 驱动。
3. 启动 MID360，记录点云/IMU 话题、frame_id、频率和配置。
4. 拉取并编译 RoboSense Airy 官方 ROS 驱动。
5. 启动 Airy，记录点云话题、frame_id、频率和配置。
6. 每跑通一个传感器，都把仓库地址、commit、启动命令、配置文件和测试结果补回项目文档。

### 风险或阻塞

- 两个雷达可能需要不同网段、静态 IP、端口或防火墙配置。
- NoMachine 远程桌面可能影响 GUI viewer 或 RViz 显示，优先用 `rostopic` 验证数据流。
- 不应同时调两个雷达，避免网络、话题、frame_id 问题混在一起。

## 2026-05-29 参考工程代码阅读

### 做了什么

- 直接读取 `F:\B2_drivers\legged_robot.zip` 中的关键 ROS1 工程文件，没有全量解压。
- 识别主工作空间和核心包：
  - `legged_ws/src/legged`
  - `legged_ws/src/legged_msgs`
  - `legged_ws/src/livox_ros_driver2`
  - `legged_ws/src/rslidar_sdk`
  - `legged_ws/src/lidar_slam_3d`
  - `legged_ws/src/point_lio`
  - `zed_ws/src/zed-ros-wrapper`
- 阅读了旧工程的 `bringup.launch`、`bootloader.launch`、雷达配置、MID360 配置、RoboSense 配置、ZED launch 和机器人驱动节点关键片段。
- 新增 `docs/reference_legged_robot_alignment.md`，记录旧工程结构和 B2 对齐方式。

### 得到的结论

- `legged_robot.zip` 是完整 ROS1 Noetic 系统工程，不是单一驱动示例。
- B2 项目应对齐它的工程组织方式，而不是照搬旧机器人私有通信协议。
- MID360 链路可参考 `livox_ros_driver2/config/MID360_config.json` 和 `pc2_MID360.launch`。
- Airy/RoboSense 链路可参考 `rslidar_sdk/config/config.yaml` 和 `start.launch`，但 `lidar_type` 必须按 Airy 实际型号修改。
- 旧工程存在多套历史 topic 命名，B2 当前阶段应先用官方默认话题跑通，再统一命名。

### 修改/新增文件

- `docs/reference_legged_robot_alignment.md`
- `PROJECT_STATUS.md`
- `docs/progress_log.md`

### 下一步

在 B2 工控机上先做 MID360：

1. 确认 MID360 和工控机 IP。
2. 按 Livox 官方驱动配置 `MID360_config.json`。
3. 启动 MID360 官方驱动。
4. 用 `rostopic list`、`rostopic hz`、`rostopic echo -n 1 <topic>/header` 验证点云和 IMU。
5. 跑通后再进入 Airy。

### 风险或阻塞

- 旧工程 MID360 配置中的 `192.168.123.90` 和 `192.168.123.114` 只能作为格式参考，不能直接用于 B2。
- 旧工程 RoboSense 配置使用 `RSHELIOS_16P`，不一定适用于 Airy。
- 旧工程 bringup 一次启动内容过多，当前 B2 第一阶段不应照搬一键启动。

## 2026-06-01

### 做了什么

- 在真实 B2 工控机上启动 MID360 官方驱动 `livox_ros_driver2`，排查 `/livox/lidar` 和 `/livox/imu` 不发布的问题。
- 定位根因为双网卡同网段（`enp3s0` 和 `enp5s0` 均在 `192.168.123.0/24`）导致系统路由默认走错网口，命令通信和数据回传未能到达正确网口。
- 通过 `ip route replace` 添加精确主机路由，强制 MID360 流量走 `enp5s0`，并在 `mid360_config.json` 中将 host_net_info 指定为 `192.168.123.100`。
- 修复后 MID360 点云 topic `/livox/lidar` 稳定输出 20 Hz、IMU topic `/livox/imu` 稳定输出 200 Hz，验证通过。

### 得到的结论

- 双网卡同网段是 Livox SDK 的已知坑点：SDK 通过 discovery 包能发现雷达，但后续数据流可能因 Linux 路由走错网口而中断。
- `mid360_config.json` 中的 `host_net_info` 必须填写**实际连接 MID360 的网口 IP**，不能依赖系统默认路由选择的那个 IP。
- 临时路由重启后会失效，长期应写入 NetworkManager/netplan 或避免两个网口同网段。

### 修改/新增文件

- `docs/troubleshooting.md`：新增故障排查记录文档，收录本次 MID360 路由问题。
- `docs/network_inventory.md`：更新 NUC 双网口信息和 MID360 连接确认。
- `docs/progress_log.md`：追加本条目。
- `PROJECT_STATUS.md`：更新阻塞项和已完成工作。

### 下一步

- 修复后 MID360 数据流已稳定，下一个目标是跑通 RoboSense Airy 官方驱动。
- 在 Airy 调试前，先记录当前系统环境、网口、设备连接情况。

### 风险或阻塞

- MID360 强制路由为临时配置，工控机重启后需要重新添加或写入持久化配置。
- Airy 可能同样涉及网络配置问题，需提前确认其网口和 IP 规划，避免和 MID360 网段冲突。

## 2026-06-01 Airy 路由修复与 RViz 可视化

### 做了什么

- 确认 Airy 物理连接在 `enp5s0`，但 `ip route get 192.168.123.101` 返回走 `enp3s0`，与 MID360 问题完全同因。
- 通过 `sudo ip route replace 192.168.123.101/32 dev enp5s0 src 192.168.123.100` 修复路由。
- 修复后在 RViz 中订阅 `/b2/sensors/airy/points` 看到点云数据。
- 创建 `b2_ws/src/b2_sensors/rviz/airy.rviz`，基于官方 `rslidar_sdk/rviz/rviz.rviz` 模板，Fixed Frame 设为 `airy_link`、Topic 设为 `/b2/sensors/airy/points`。
- 更新 `CMakeLists.txt` 安装规则，加入 `rviz/` 目录。
- 在 `docs/troubleshooting.md` 中新增 Airy 路由问题条目，并添加通用排查前置说明。

### 得到的结论

- MID360 和 Airy 皆因双网卡同网段导致路由走错，修复方式完全一致：对每个雷达 IP 添加 `/32` 精确主机路由。
- Airy 点云话题 `/b2/sensors/airy/points` 已在 RViz 中确认可见，数据链路验证通过。
- 当前 `192.168.123.0/24` 网段内两条雷达路由均已建立，但均为临时配置。

### 修改/新增文件

- `b2_ws/src/b2_sensors/rviz/airy.rviz`：新增 Airy RViz 配置文件。
- `b2_ws/src/b2_sensors/CMakeLists.txt`：安装规则新增 `rviz/`。
- `docs/troubleshooting.md`：新增 Airy 路由问题条目，添加通用排查前置。
- `docs/progress_log.md`：追加本条目。
- `PROJECT_STATUS.md`：更新阻塞项和已完成工作。

### 后续补充

- Airy 验证结果已实际确认：`rostopic hz` 10 Hz 稳定，`rostopic echo` header 确认通过。
- frame_id 初始输出为 `rslidar`（默认值），根因为 `airy_config.yaml` 中 `frame_id` 写在了 `driver` 段而非 SDK 实际读取的 `ros.ros_frame_id` 字段（详见下方 2026-06-01 Airy frame_id 修复）。

### 风险或阻塞

- 两条雷达路由均为临时配置，工控机重启后需要重新添加。

## 2026-06-01 Airy frame_id 修复

### 做了什么

- Airy 点云 header 中 `frame_id` 输出为默认值 `rslidar` 而非配置的 `airy_link`。
- 排查发现 `airy_config.yaml` 中 `frame_id: airy_link` 放在了 `driver` 段，但 `rslidar_sdk` 实际读取的是 `ros.ros_frame_id` 字段。
- 修复：`driver` 段删除 `frame_id: airy_link`；`ros` 段新增 `ros_frame_id: airy_link`。
- 修复后重启 Airy 驱动，`rostopic echo` header 确认 `frame_id: "airy_link"`。

### 得到的结论

- `rslidar_sdk` 的 frame_id 配置路径是 `lidar[0].ros.ros_frame_id`，不是 `lidar[0].driver.frame_id`。
- Airy 全部验收项通过：话题 `/b2/sensors/airy/points`、frame_id `airy_link`、频率 10 Hz。

### 修改/新增文件

- `b2_ws/src/b2_sensors/config/airy_config.yaml`：修复 frame_id 字段位置。
- `AGENTS.md`：新增 Windows → Ubuntu 跨设备同步规则。
- `docs/progress_log.md`：追加本条目。
- `PROJECT_STATUS.md`：更新第一阶段完成状态。

### 下一步

- 两个雷达均已跑通，第一阶段传感器数据链路验证完成。
- 下一步可进入 ZED 深度相机驱动验证，或先做两个雷达的持久化路由方案。

### 风险或阻塞

- 两条雷达路由均为临时配置（`ip route replace`），工控机重启后失效。

## 2026-05-29 创建传感器工作空间

### 做了什么

- 创建 `b2_ws` 作为后续工程实现工作空间。
- 当前只创建传感器相关 ROS1 包 `b2_sensors`。
- 创建 MID360 和 Airy 的 launch/config/docs/scripts 骨架。
- 没有创建 B2 本体驱动、Unitree SDK2、SLAM、导航或运动控制相关代码。

### 得到的结论

- 后续实现工作统一放在 `b2_ws`。
- 当前阶段只完善 `b2_ws/src/b2_sensors`。
- `mid360_config.json` 和 `airy_config.yaml` 仍是模板，必须在 B2 工控机上替换真实 IP、端口、型号和 topic。

### 修改/新增文件

- `b2_ws/README.md`
- `b2_ws/src/b2_sensors/package.xml`
- `b2_ws/src/b2_sensors/CMakeLists.txt`
- `b2_ws/src/b2_sensors/launch/mid360.launch`
- `b2_ws/src/b2_sensors/launch/airy.launch`
- `b2_ws/src/b2_sensors/config/mid360_config.json`
- `b2_ws/src/b2_sensors/config/airy_config.yaml`
- `b2_ws/src/b2_sensors/docs/sensor_topics.md`
- `b2_ws/src/b2_sensors/scripts/check_sensor_topics.sh`
- `PROJECT_STATUS.md`
- `docs/progress_log.md`

### 下一步

在 B2 工控机上：

1. 将 `b2_ws` 放到 ROS1 Noetic 环境中。
2. 拉取或安装 `livox_ros_driver2`。
3. 替换 `b2_sensors/config/mid360_config.json` 中的 PC IP 和 MID360 IP。
4. 编译工作空间。
5. 运行 `roslaunch b2_sensors mid360.launch`。
6. 用 `scripts/check_sensor_topics.sh` 或手动 `rostopic` 命令验证数据。

### 风险或阻塞

- `airy_config.yaml` 中的 `REPLACE_WITH_AIRY_LIDAR_TYPE` 必须根据 Airy 官方驱动支持型号确认后才能启动。
- `mid360_config.json` 中的占位 IP 不能直接使用。
- 当前 Windows 侧无法验证 catkin 编译，需到 B2 工控机 ROS1 Noetic 环境中验证。

## 2026-05-29 拉取传感器驱动源码

### 做了什么

- 创建 `b2_ws/src/third_party/`。
- 拉取 Livox MID360 官方 ROS 驱动：
  - `https://github.com/Livox-SDK/livox_ros_driver2.git`
  - commit: `13eb05e4e6dd7a765b934d0c5fd6236676a57b49`
- 拉取 RoboSense 官方 ROS 驱动：
  - `https://github.com/RoboSense-LiDAR/rslidar_sdk.git`
  - commit: `78d2abb7f0c21f789a606d584475c631d5118dc3`
  - submodule `src/rs_driver`: `4eeadace465023db65a63fc8ef680dfaaca5812c`
- 确认 `rslidar_sdk` 支持 RS-LiDAR-AIRY，对应 `lidar_type: RSAIRY`。
- 将 `b2_sensors/config/airy_config.yaml` 中 Airy 类型从占位值改为 `RSAIRY`。
- 新增 `b2_ws/src/third_party/README.md` 记录第三方驱动来源和 commit。

### 得到的结论

- MID360 和 Airy 两个已知雷达的官方驱动源码已经放入当前工作空间。
- Livox ROS1 构建需要使用官方 `./build.sh ROS1`，它会复制 `package_ROS1.xml` 并从工作空间根目录运行 `catkin_make`。
- Airy 在 `rslidar_sdk` 中应使用 `RSAIRY`。
- 用户提到“三个雷达”，但当前项目记录只有 MID360 和 Airy 两个雷达；第三个雷达型号仍需确认。

### 修改/新增文件

- `b2_ws/src/third_party/livox_ros_driver2/`
- `b2_ws/src/third_party/rslidar_sdk/`
- `b2_ws/src/third_party/README.md`
- `b2_ws/src/b2_sensors/config/airy_config.yaml`
- `b2_ws/src/b2_sensors/docs/sensor_topics.md`
- `b2_ws/README.md`
- `PROJECT_STATUS.md`
- `docs/progress_log.md`

### 下一步

在 B2 工控机上：

1. 确认第三个雷达型号。如果没有第三个雷达，按 MID360 和 Airy 两个链路推进。
2. 先构建并启动 MID360：
   ```bash
   cd ~/b2_ws/src/third_party/livox_ros_driver2
   source /opt/ros/noetic/setup.bash
   ./build.sh ROS1
   ```
3. 替换 `b2_sensors/config/mid360_config.json` 中的 PC IP 和 MID360 IP。
4. 启动：
   ```bash
   roslaunch b2_sensors mid360.launch
   ```
5. 再构建并启动 Airy：
   ```bash
   cd ~/b2_ws
   catkin_make
   source devel/setup.bash
   roslaunch b2_sensors airy.launch
   ```

### 风险或阻塞

- Windows 当前只完成源码拉取和配置模板更新，不能验证 ROS1 编译。
- MID360 配置仍有占位 IP。
- Airy 端口是否为默认 `6699/7788` 需要实机确认。
- 第三个雷达型号未确认，暂未拉取第三个驱动。

## 2026-05-29 创建雷达测试 launch

### 做了什么

- 按旧工程 `launch/hardwares/` 风格新增雷达测试入口。
- 新增 MID360 单雷达测试 launch。
- 新增 Airy 单雷达测试 launch。
- 新增雷达组合测试入口。
- 新增 `radar_topic_check.py`，用于等待点云/IMU 话题、读取一帧 header、估算短窗口频率。
- 更新 `b2_sensors` 的 CMake 安装规则和说明文档。

### 得到的结论

- 当前测试结构已向旧狗工程靠齐，但保持更小粒度：只启动雷达和话题检查，不启动 SLAM、导航或 B2 本体控制。
- MID360 默认检查 `/livox/lidar` 和 `/livox/imu`。
- Airy 默认检查 `/b2/sensors/airy/points`。

### 修改/新增文件

- `b2_ws/src/b2_sensors/scripts/radar_topic_check.py`
- `b2_ws/src/b2_sensors/launch/hardwares/mid360_test.launch`
- `b2_ws/src/b2_sensors/launch/hardwares/airy_test.launch`
- `b2_ws/src/b2_sensors/launch/hardwares/radar_bringup_test.launch`
- `b2_ws/src/b2_sensors/CMakeLists.txt`
- `b2_ws/src/b2_sensors/docs/sensor_topics.md`
- `b2_ws/README.md`
- `PROJECT_STATUS.md`
- `docs/progress_log.md`

### 验证

- 已在 Windows 侧用 `D:\Tools\Anaconda3\envs\Codex\python.exe -m py_compile` 做 `radar_topic_check.py` 语法检查，通过。
- 尚未在 ROS1 Noetic/catkin 环境中编译验证。

### 下一步

在 B2 工控机上执行：

```bash
cd ~/b2_ws/src/third_party/livox_ros_driver2
source /opt/ros/noetic/setup.bash
./build.sh ROS1
source ~/b2_ws/devel/setup.bash
roslaunch b2_sensors hardwares/mid360_test.launch
```

MID360 跑通后再执行：

```bash
cd ~/b2_ws
catkin_make
source devel/setup.bash
roslaunch b2_sensors hardwares/airy_test.launch
```

### 风险或阻塞

- `radar_topic_check.py` 依赖 ROS1 Noetic 的 `rospy` 和 `rostopic`，只能在机器人 ROS 环境中运行。
- 若从 Windows 拷贝到 Linux 后脚本没有执行权限，需要在 B2 工控机执行 `chmod +x src/b2_sensors/scripts/radar_topic_check.py`。
- MID360 和 Airy 的真实 IP、端口、topic 仍需实机确认。

## 2026-05-29 B2 工控机编译与 launch 查找问题

### 做了什么

- 用户在 B2 工控机 `~/b2_ws` 中执行：
  ```bash
  source /opt/ros/noetic/setup.bash
  catkin_make -DROS_EDITION=ROS1
  source devel/setup.bash
  ```
- 编译通过，`rslidar_sdk_node` 和 `livox_ros_driver2_node` 均构建成功。
- 用户执行：
  ```bash
  roslaunch b2_sensors hardwares/mid360_test.launch
  ```
  报错：`RLException: [hardwares/mid360_test.launch] is neither a launch file in package [b2_sensors] nor is [b2_sensors] a launch file name`。

### 得到的结论

- 当前问题不是驱动编译失败，而是 ROS launch 资源查找失败。
- 为避免包内子目录 launch 调用不稳定，新增根目录 wrapper launch。

### 修改/新增文件

- `b2_ws/src/b2_sensors/launch/mid360_test.launch`
- `b2_ws/src/b2_sensors/launch/airy_test.launch`
- `b2_ws/src/b2_sensors/launch/radar_bringup_test.launch`
- `b2_ws/README.md`
- `b2_ws/src/b2_sensors/docs/sensor_topics.md`
- `docs/progress_log.md`

### 下一步

同步最新 `b2_ws/src/b2_sensors/launch/` 到 B2 工控机后，优先执行：

```bash
cd ~/b2_ws
source devel/setup.bash
rospack find b2_sensors
ls $(rospack find b2_sensors)/launch
ls $(rospack find b2_sensors)/launch/hardwares
roslaunch b2_sensors mid360_test.launch
```

如果仍要直接执行子目录 launch，用绝对路径：

```bash
roslaunch $(rospack find b2_sensors)/launch/hardwares/mid360_test.launch
```

Follow-up: root wrapper launch files and `launch/hardwares/` files must not share the same basename, because `roslaunch b2_sensors <file.launch>` searches recursively and reports duplicate launch names. Hardware-layer files were renamed to `mid360_hardware_test.launch`, `airy_hardware_test.launch`, and `radar_hardware_bringup_test.launch`.

## 2026-05-29 - Record sensor LAN IPs and MID360 no-topic failure

### What changed
- Recorded current LAN addresses in `docs/network_inventory.md`: AC `192.168.110.100`, Airy `192.168.123.101`, MID360 `192.168.123.114`, B2 `192.168.123.161`, warning/input light `192.168.123.105`, NUC `192.168.123.222`.
- Updated `b2_ws/src/b2_sensors/config/mid360_config.json` so Livox host IP fields use NUC `192.168.123.222` and MID360 device IP uses `192.168.123.114`.
- Fixed root wrapper launch files so arguments such as `run_check:=false` pass through to `launch/hardwares/`.

### Latest result
- On the B2 machine, `livox_ros_driver2` starts and parses `mid360_config.json`.
- The checker fails because `/livox/lidar` and `/livox/imu` do not appear within 15 seconds.

### Current conclusion
- The catkin build and `roslaunch b2_sensors mid360_test.launch` entrypoint are working.
- The remaining MID360 boundary is network/data stream/topic publication, not B2 SDK or robot motion.

### Next step
- Redeploy the updated workspace to the B2 NUC.
- Rerun MID360 with `run_check:=false`.
- Inspect `rostopic list`, `ping 192.168.123.114`, NUC interface IP, and UDP packets from MID360.

## 2026-05-29 - Correct NUC host IP after checking `ip addr`

### What changed
- Latest B2 NUC `ip addr` shows `enp3s0=192.168.123.231/24` and `enp5s0=192.168.123.100/24`.
- NoMachine is connected through `192.168.123.231`, so the previously recorded `192.168.123.222` is not the current host IP.
- Updated `b2_ws/src/b2_sensors/config/mid360_config.json` so all Livox `host_net_info` IP fields use `192.168.123.231`.
- Updated `docs/network_inventory.md` and `b2_ws/src/b2_sensors/docs/sensor_topics.md`.

### Current conclusion
- The previous MID360 no-topic failure is very likely caused by the driver asking MID360 to send UDP data to `192.168.123.222`, which the NUC does not currently own.

### Next step
- Copy the updated `mid360_config.json` to the B2 NUC or redeploy the refreshed workspace zip.
- Rerun `roslaunch b2_sensors mid360_test.launch run_check:=false`.
- If no topic appears, check whether UDP from `192.168.123.114` reaches `192.168.123.231` with `tcpdump`.

## 2026-05-29 - MID360 targets NUC `192.168.123.100` but topics still absent

### What changed
- Debugging found MID360 is sending messages to the NUC interface `192.168.123.100`, not the NoMachine address `192.168.123.231`.
- Updated `b2_ws/src/b2_sensors/config/mid360_config.json` so all Livox `host_net_info` fields use `192.168.123.100`.
- Updated `docs/network_inventory.md` and `b2_ws/src/b2_sensors/docs/sensor_topics.md` to mark `192.168.123.100` as the current MID360 host IP.

### Latest result
- After changing host IP to `192.168.123.100`, MID360 ROS topics still did not appear.

### Current conclusion
- The previous `192.168.123.231` hypothesis was incomplete.
- Current problem is now narrower: either the running launch is still using stale config, UDP is reaching the NIC but not the expected Livox ports/process, or the driver is not binding/decoding the stream as expected.

### Next step
- On B2 NUC, verify the exact config used by ROS with `cat $(rospack find b2_sensors)/config/mid360_config.json`.
- Launch with `run_check:=false`, then check `rostopic list`.
- In parallel, run `sudo tcpdump -ni enp5s0 host 192.168.123.114` and port-specific checks for `56301` and `56401`.

## 2026-06-02 - init script blocked by empty RoboSense manifest

### What happened
- On the B2 NUC, `bash init_b2_ws.sh` reached `[5/6] 编译` and then `catkin_make` failed on `/home/legged/b2_ws/src/third_party/rslidar_sdk/package.xml`.
- Error: `The manifest contains invalid XML: no element found: line 1, column 0`.

### Evidence
- The local Windows workspace copy of `b2_ws/src/third_party/rslidar_sdk/package.xml` is valid and non-empty.
- `init_b2_ws.sh` only overwrites Livox `package.xml`; it does not intentionally overwrite RoboSense `package.xml`.

### Current conclusion
- The B2-side `rslidar_sdk/package.xml` is probably an empty or corrupted file from sync/extract state, not a source design issue.

### What changed
- Added a RoboSense manifest guard to `init_b2_ws.sh`.
- If `src/third_party/rslidar_sdk/package.xml` is missing or 0 bytes, the script restores the expected `rslidar_sdk` package manifest before `catkin_make`.
- Refreshed `b2_ws.zip`.

### Verification
- Windows-side `bash -n init_b2_ws.sh` could not run because WSL is unavailable.
- The next verification must be on the B2 NUC by rerunning `bash init_b2_ws.sh`.

### Next step
- Copy the refreshed `init_b2_ws.sh` or refreshed `b2_ws.zip` to the B2 NUC.
- Rerun `bash init_b2_ws.sh`.
- If compile fails again, inspect `stat ~/b2_ws/src/third_party/rslidar_sdk/package.xml` and the next package error.

## 2026-06-02 - init script blocked because `b2_ws/src` is missing

### What happened
- On the B2 NUC, `bash init_b2_ws.sh` stopped at line-ending repair:
  `find: '/home/legged/b2_ws/src': No such file or directory`.
- The home directory contains both `b2_ws/` and `b2_ws.zip`, but the existing `b2_ws/` directory is incomplete because it has no `src/`.

### Current conclusion
- This is not a catkin or ROS package error yet.
- The workspace directory on the B2 NUC must be restored from `b2_ws.zip` before initialization can continue.

### What changed
- Rewrote `init_b2_ws.sh` with ASCII-only output to avoid Windows/Linux encoding issues.
- Added a workspace-structure guard: if `b2_ws/src` is missing, the script attempts `unzip -oq b2_ws.zip -d <script_dir>` and verifies that `b2_ws/src` exists before continuing.
- Refreshed `b2_ws.zip`.

### Next step
- Copy the refreshed `init_b2_ws.sh` to `/home/legged/`, or copy the refreshed `b2_ws.zip` package again.
- On the B2 NUC, run `bash init_b2_ws.sh`.
- If using the old script, manually run `unzip -oq ~/b2_ws.zip -d ~` before `bash init_b2_ws.sh`.

## 2026-06-02 - ZED duplicate package names caused by symlinks

### What happened
- On the B2 NUC, `catkin_make` failed after ZED symlink creation.
- Error pattern:
  - `Multiple packages found with the same name "zed_interfaces"`
  - `Multiple packages found with the same name "zed_nodelets"`
  - `Multiple packages found with the same name "zed_ros"`
  - `Multiple packages found with the same name "zed_wrapper"`

### Current conclusion
- `catkin_make` recursively discovers the original ZED packages inside `src/third_party/zed-ros-wrapper/`.
- The init script also created symlinks at `src/zed_wrapper`, `src/zed_nodelets`, `src/zed_ros`, and `src/zed_interfaces`.
- This creates two package paths for each ZED package, so catkin rejects the workspace.

### What changed
- Updated `init_b2_ws.sh` step 4 to clean stale ZED symlinks instead of creating them.
- Updated `b2_ws/src/third_party/README.md` to state that ZED packages should remain under `third_party/zed-ros-wrapper` directly.
- Refreshed `b2_ws.zip`.

### Next step
- Sync the refreshed `init_b2_ws.sh` to the B2 NUC before rerunning.
- Or manually remove stale symlinks once and make sure the old script does not recreate them:
  `rm -f ~/b2_ws/src/zed_wrapper ~/b2_ws/src/zed_nodelets ~/b2_ws/src/zed_ros ~/b2_ws/src/zed_interfaces ~/b2_ws/src/zed-ros-interfaces`.

## 2026-06-02 - Livox compiled through ROS2 branch without `ROS_EDITION`

### What happened
- After ZED duplicate package names were fixed, `catkin_make` traversed 7 packages including `livox_ros_driver2`.
- CMake failed in `third_party/livox_ros_driver2/CMakeLists.txt` while looking for `ament_cmake_auto`.

### Evidence
- Livox `CMakeLists.txt` uses `if(ROS_EDITION STREQUAL "ROS1")`; otherwise it enters the ROS2 branch and calls `find_package(ament_cmake_auto REQUIRED)`.
- Livox official `build.sh ROS1` runs `catkin_make -DROS_EDITION=ROS1`.
- The init script was running `catkin_make -DCMAKE_BUILD_TYPE=Release` without `-DROS_EDITION=ROS1`.

### Current conclusion
- The failure is caused by missing Livox CMake option, not by missing ROS2 packages.

### What changed
- Updated `init_b2_ws.sh` to run `catkin_make -DCMAKE_BUILD_TYPE=Release -DROS_EDITION=ROS1`.
- Updated `b2_ws/src/third_party/README.md` build examples to include `-DROS_EDITION=ROS1`.
- Refreshed `b2_ws.zip`.

### Next step
- Sync the refreshed `init_b2_ws.sh` to the B2 NUC.
- From `~/b2_ws`, rerun `catkin_make -DCMAKE_BUILD_TYPE=Release -DROS_EDITION=ROS1`, or rerun `bash ~/init_b2_ws.sh` after syncing.

## 2026-06-02 - Livox SDK enum mismatch for `kLivoxLidarTypeMid360s`

### What happened
- After forcing `ROS_EDITION=ROS1`, Livox ROS1 message generation succeeded, but C++ compile failed in `src/comm/pub_handler.cpp`.
- Error: `kLivoxLidarTypeMid360s is not a member of LivoxLidarDeviceType`.

### Current conclusion
- The checked-out `livox_ros_driver2` source references a newer or different SDK enum member, but the SDK headers available on the B2 NUC do not define `kLivoxLidarTypeMid360s`.
- The current hardware is MID360, not MID360s, so this compatibility branch is not required for the present robot.

### What changed
- Updated `b2_ws/src/third_party/livox_ros_driver2/src/comm/pub_handler.cpp` to only check `LivoxLidarDeviceType::kLivoxLidarTypeMid360`.
- Refreshed `b2_ws.zip`.

### Next step
- Sync the patched `pub_handler.cpp` or refreshed `b2_ws.zip` to the B2 NUC.
- Rerun `catkin_make -DCMAKE_BUILD_TYPE=Release -DROS_EDITION=ROS1`.

## 2026-06-02 - Full sensor workspace compile passed on B2 NUC

### What happened
- User reported that the B2 NUC workspace compile now succeeds after applying the Livox SDK enum compatibility patch.
- The prior blocking issues are resolved:
  - incomplete `b2_ws/src` workspace state,
  - empty/corrupt `rslidar_sdk/package.xml`,
  - duplicate ZED package names from symlinks,
  - missing `-DROS_EDITION=ROS1`,
  - Livox `kLivoxLidarTypeMid360s` enum mismatch.

### Current conclusion
- The current `b2_ws` version is a usable ROS1 Noetic sensor-driver workspace for the verified radar drivers and prepared ZED wrapper integration.
- Third-party source directories and `b2_ws.zip` remain ignored by git; third-party patch details are tracked in this progress log and `b2_ws/src/third_party/README.md`.

### What changed
- `init_b2_ws.sh` is the current B2-side initialization entrypoint.
- `clean_b2_ws.sh` provides an ASCII-only cleanup helper for build/devel and stale ZED symlinks.
- Refreshed `b2_ws.zip` for manual transfer to the B2 NUC.

### Next step
- Source the compiled workspace on the B2 NUC:
  `source ~/b2_ws/devel/setup.bash`.
- Re-run radar smoke checks if needed:
  `roslaunch b2_sensors mid360_test.launch` and `roslaunch b2_sensors airy_test.launch`.
- Start ZED validation with one camera first, preferably front-up:
  `roslaunch b2_sensors zed_front_up_test.launch`.

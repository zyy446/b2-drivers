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

## 2026-06-02 - MID360 runtime no-topic after compile success

### What happened
- After the workspace compiled successfully, MID360 runtime test still did not publish `/livox/lidar` or `/livox/imu`.
- Log shows the device is detected:
  `handle:1920706752`, `dev_type:9`, `sn:47MDM4R0020537`, `cmd_port:56100`.
- Driver repeatedly reports:
  `Query livox lidar Fw type failed, the status:-4`.

### Current conclusion
- This is no longer a compile problem.
- MID360 discovery works, but command/query or data return path is still failing before ROS topics are created.
- Given the previous dual-NIC findings, first suspect the temporary route to MID360 was lost after rebuild/restart, or traffic is still leaving through the wrong interface on the `192.168.123.0/24` subnet.

### Next step
- On B2 NUC, check route selection:
  `ip route get 192.168.123.114`.
- Expected path should use `dev enp5s0` and `src 192.168.123.100`.
- If not, restore the temporary route:
  `sudo ip route replace 192.168.123.114/32 dev enp5s0 src 192.168.123.100`.
- Then rerun `roslaunch b2_sensors mid360_test.launch run_check:=false` and inspect `rostopic list`.

## 2026-06-02 - MID360 and Airy smoke tests passed after route correction

### What happened
- User confirmed both MID360 and Airy tests succeeded after restoring the correct radar routes.
- The runtime no-topic issue was caused by the same dual-NIC same-subnet route ambiguity seen earlier.

### Current conclusion
- `enp3s0=192.168.123.231` is the remote-login/NoMachine path.
- `enp5s0=192.168.123.100` is the radar-side physical link and should be used as the sensor host IP.
- Linux routing is not random, but when two NICs share `192.168.123.0/24`, the kernel may select the wrong `/24` route by metric/order unless radar `/32` host routes are installed.

### Verified route commands
```bash
sudo ip route replace 192.168.123.114/32 dev enp5s0 src 192.168.123.100
sudo ip route replace 192.168.123.101/32 dev enp5s0 src 192.168.123.100
```

### Next step
- Persist these routes through NetworkManager, netplan, or a startup script before treating the radar setup as reboot-stable.
- Continue with ZED single-camera validation.

## 2026-06-02 - Start ZED single-camera validation

### Plan
- Start with one ZED only, using the `front_up` entrypoint.
- Keep `serial_number: 0` for the first test only if exactly one ZED is connected.
- Validate these topics:
  - `/zed_front_up/zed_node/left/image_rect_color`
  - `/zed_front_up/zed_node/depth/depth_registered`
  - `/zed_front_up/zed_node/point_cloud/cloud_registered`

### Command
```bash
cd ~/b2_ws
source devel/setup.bash
roslaunch b2_sensors zed_front_up_test.launch
```

### Next step
- If this passes, record the actual camera serial number and write it into `b2_sensors/config/zed_front_up.yaml`.

## 2026-06-02 - ZED front-up launch opened camera but checker/config failed

### What happened
- B2 NUC detects three ZED 2i devices via USB.
- ZED SDK is installed and `zed_front_up_test.launch` opens a ZED 2i successfully.
- Camera opened with serial number `32046726`.
- `zed_topic_check.py` crashed with `TypeError: unhashable type: 'list'` because ROS Noetic `rostopic.get_topic_list()` returned a tuple/list structure the checker did not flatten.
- ZED wrapper logged `Camera Grab Framerate -> 0`, `point_cloud_freq -> 0 Hz`, then the node died with `Duration has to be finite`.

### Current conclusion
- Hardware, GPU, ZED SDK, and wrapper startup are basically working.
- The current failure is caused by local config/checker compatibility:
  - `zed_common.yaml` used wrong/old parameter names (`resolution`, `frame_rate`, and `depth.point_cloud_freq`).
  - ZED wrapper 4.2.5 reads `general.grab_resolution`, `general.grab_frame_rate`, `general.pub_frame_rate`, and top-level `point_cloud_freq`.

### What changed
- Updated `b2_ws/src/b2_sensors/config/zed_common.yaml` to use ZED wrapper 4.2.5 parameter names.
- Updated all three ZED camera config files to use array-form `pos_tracking.initial_base_pose`.
- Fixed `b2_ws/src/b2_sensors/scripts/zed_topic_check.py` topic-list parsing.
- Refreshed `b2_ws.zip`.

### Next step
- Sync updated `b2_sensors/config/zed_*.yaml` and `b2_sensors/scripts/zed_topic_check.py` to B2 NUC.
- Rebuild or rerun `catkin_make -DCMAKE_BUILD_TYPE=Release -DROS_EDITION=ROS1`.
- Retry `roslaunch b2_sensors zed_front_up_test.launch`.

## 2026-06-02 - ZED front-up topics appeared, then implicit tracking waited for TF

### What happened
- `zed_topic_check.py` finished cleanly after detecting ZED topics.
- ZED wrapper opened serial `32046726` and advertised image, depth, point cloud, and IMU topics.
- Frequency measurement warned: `cannot unpack non-iterable NoneType object`.
- ZED wrapper then logged `Starting Positional Tracking` and waited for static transforms, eventually warning about missing `ROBOT STATE PUBLISHER`.

### Current conclusion
- Front-up ZED hardware and ROS topics are now basically working.
- The checker frequency warning is a bug in the local helper when `rostopic.ROSTopicHz.get_hz()` returns `None`.
- The TF warning is caused by ZED wrapper internal behavior: subscribing to depth/point-cloud with `depth_stabilization` enabled can require positional tracking/static transforms even when `pos_tracking_enabled=false`.

### What changed
- Updated `zed_topic_check.py` to handle `get_hz() is None` before unpacking.
- Set `depth.depth_stabilization: 0` in `zed_common.yaml` for the sensor-driver validation stage.

### Next step
- Sync `zed_common.yaml` and `zed_topic_check.py` to the B2 NUC.
- Rerun `catkin_make -DCMAKE_BUILD_TYPE=Release -DROS_EDITION=ROS1`.
- Retry `roslaunch b2_sensors zed_front_up_test.launch`.

## 2026-06-02 - ZED front-up auto camera ID became unstable

### What happened
- A later `zed_front_up_test.launch` run repeatedly reported `CAMERA NOT DETECTED`.
- The wrapper was still trying `LIVE CAMERA with ID 0`.
- Earlier successful startup identified the actual opened camera as `S/N 32046726`.

### Current conclusion
- With multiple ZED cameras connected, `serial_number: 0` / camera ID auto-detect is not reliable enough for named camera roles.
- Front-up should be fixed to the verified serial number before continuing single-camera validation.

### What changed
- Set `zed_front_up.launch` default `zed_serial_number` to `32046726`.
- Set `b2_sensors/config/zed_front_up.yaml` `general.serial_number` to `32046726`.

### Next step
- Sync `zed_front_up.launch` and `zed_front_up.yaml` to B2 NUC.
- Before relaunch, ensure no stale ZED process is running, then retry `roslaunch b2_sensors zed_front_up_test.launch`.

## 2026-06-02 - ZED front-up ROS master still running

### What happened
- `roslaunch b2_sensors zed_front_up_test.launch` is still running as PID `27451`.
- The launch log shows ZED front-up opened successfully with `S/N 32046726`, advertised topics, and `zed_topic_check.py` passed.
- A separate terminal still reported `Unable to communicate with master` when running `rostopic list`.

### Current conclusion
- The ZED data link is working, but the query/view terminal is not communicating with the same ROS master used by the launch process.
- Keep the launch terminal alive while using `rostopic`, `rqt_image_view`, or RViz from a second terminal.

### Next step
- In the query/view terminal, source `~/b2_ws/devel/setup.bash`, check `echo $ROS_MASTER_URI`, then use `rosnode list` and `rostopic list`.

## 2026-06-02 - ZED serial `32046726` identified as rear camera

### What happened
- User viewed the image stream and confirmed the camera opened with serial `32046726` is physically the rear camera, not front-up.

### Current conclusion
- The previous `zed_front_up` test verified the ZED data link and SDK operation, but the physical role assignment was wrong.
- Serial `32046726` should be assigned to `zed_rear`.
- `zed_front_up` serial remains TBD.

### What changed
- Moved serial `32046726` from `zed_front_up` config/launch to `zed_rear` config/launch.
- Updated `b2_sensors/docs/sensor_topics.md` with corrected camera-role mapping.

### Next step
- Test `zed_rear_test.launch` for the now-correct rear role.
- Identify the true front-up and front-down serials one at a time by visual inspection.

## 2026-06-03 - Add current b2_ws engineering roadmap

### What changed
- Re-read the usable directory evidence from `legged_robot.zip` and compared it with current `b2_ws`.
- Added `docs/superpowers/plans/2026-06-03-b2-ws-engineering-roadmap.md` as the current execution roadmap.
- Updated `README.md`, `PROJECT_STATUS.md`, and `PROJECT_OVERVIEW.md` so future sessions start from the new roadmap instead of the older SDK-first plan.

### Current conclusion
- `b2_ws` should align with `legged_robot.zip` at the engineering-organization level: message contracts, sensor package, bringup package, tools, perception, SLAM, navigation, driver, safety, and task layers should be separated.
- `b2_ws` should not copy old robot protocols, old IP/port settings, or one-shot full bringup behavior from `legged_robot.zip`.
- Current working `b2_sensors` entries should remain stable while ZED role assignment continues.

### Modified files
- `README.md`
- `PROJECT_STATUS.md`
- `PROJECT_OVERVIEW.md`
- `docs/progress_log.md`
- `docs/superpowers/plans/2026-06-03-b2-ws-engineering-roadmap.md`

### Next step
- Follow the new roadmap Stage 1: test `zed_rear_test.launch` for serial `32046726`, then identify the true front-up and front-down ZED serials one at a time.
- If radar routes are lost after reboot and block testing, switch temporarily to roadmap Stage 2 and create route check/application tooling.

### Risk or blocker
- The roadmap is intentionally not frozen. If real B2 NUC behavior contradicts a package boundary, launch structure, or stage order, update the roadmap before implementing the changed structure.

## 2026-06-03 - Consolidate project Markdown documents

### What changed
- Created `docs/project/` as the unified folder for project-level Markdown handoff documents.
- Moved root project status and overview documents into `docs/project/`.
- Moved project-level logs and reference records from `docs/` into `docs/project/`.
- Updated `README.md` and `AGENTS.md` so future sessions use the new paths.

### Moved files
- `PROJECT_STATUS.md` -> `docs/project/PROJECT_STATUS.md`
- `PROJECT_OVERVIEW.md` -> `docs/project/PROJECT_OVERVIEW.md`
- `docs/progress_log.md` -> `docs/project/progress_log.md`
- `docs/network_inventory.md` -> `docs/project/network_inventory.md`
- `docs/troubleshooting.md` -> `docs/project/troubleshooting.md`
- `docs/reference_legged_robot_alignment.md` -> `docs/project/reference_legged_robot_alignment.md`

### Current conclusion
- Root directory should stay as an entry point, not a document archive.
- `README.md` and `AGENTS.md` remain at the root because they are the first-read entry and agent rules.
- ROS package-local docs remain in their package folders, such as `b2_ws/src/b2_sensors/docs/sensor_topics.md`.

### Next step
- Continue using `docs/project/PROJECT_STATUS.md` and `docs/project/progress_log.md` for all status handoff updates.

### Risk or blocker
- Any external notes or scripts that still reference the old root paths must be updated to the new `docs/project/` paths.

## 2026-06-03 - ZED Diagnostic reports USB 2.0 connection

### What happened
- `lsusb | grep -i "2b03"` showed six Stereolabs USB entries, consistent with three ZED 2i cameras exposing multiple interfaces.
- `ZED_Explorer` GUI still showed only one camera in the USB dropdown.
- Running `/usr/local/zed/tools/ZED_Diagnostic -c` produced:
  - `Camera Test Diagnostic : Failed`
  - `Specific resolutions are not available Replug your device or connect the camera to another USB 3.0 port.`
  - `Devices Diagnostic : Failed`
  - `USB 2.0 connection detected Please connect your camera to an USB 3.0 port.`

### Current conclusion
- The current blocker is not simply "unknown serial number"; the SDK can only open the currently visible ZED as a USB 2.0 device.
- `lsusb` proves Linux sees the devices at USB enumeration level, but ZED SDK serial discovery requires a valid USB3 connection for each camera.
- The unrelated warnings about object detection module, missing `glxinfo`, and AI model optimization are not the immediate cause of the camera enumeration failure.

### Next step
- Run `/usr/local/zed/tools/ZED_Explorer --all` to see whether SDK can list any additional camera serial numbers.
- Run `lsusb -t` and check whether each ZED path is `5000M` or higher, not `480M`.
- If only one camera can run as USB3 at a time, unplug the others and identify each ZED one by one on a known-good USB3 port/cable, then physically label rear/front-up/front-down.
- Avoid USB2 ports, passive extensions, weak hubs, and putting all three ZED cameras on the same constrained USB root path while identifying serials.

### Risk or blocker
- Until USB3 connectivity is fixed or each camera is identified individually, `zed_front_up` and `zed_front_down` serial assignment remains blocked.

## 2026-06-03 - `lsusb -t` confirms only one ZED is on USB3

### What happened
- User ran `lsusb -t` on the B2 NUC after ZED Diagnostic reported USB2 mode.
- USB topology shows:
  - `Bus 02` root hub: `20000M`; one ZED video device on `Port 3`, `Dev 2`, `5000M`.
  - `Bus 01` root hub: `480M`; one ZED video device on `Port 5 -> Dev 7`, `480M`.
  - `Bus 01` root hub: `480M`; one ZED video device on `Port 6 -> Dev 10`, `480M`.

### Current conclusion
- Only one ZED is currently connected through a USB3/SuperSpeed path.
- The other two ZED cameras are behind USB2-speed hub paths, so ZED SDK/Explorer not listing them as usable cameras is expected.
- The immediate blocker is physical USB topology, not ROS launch, ZED YAML, or camera serial assignment.

### Next step
- Move the two 480M ZED cameras to known USB3 ports/cables and rerun `lsusb -t`; each ZED should show `5000M` or higher.
- If the B2 NUC only has one usable USB3 path, identify each camera one at a time by plugging it into the known-good USB3 port and running `/usr/local/zed/tools/ZED_Explorer --all`.
- For simultaneous three-camera operation, avoid USB2 hubs and weak passive extensions; use separate USB3 root paths if available, or a powered USB3 hub/controller with enough bandwidth.

### Risk or blocker
- Three ZED 2i cameras may exceed the practical bandwidth of one USB controller/hub. Even after serial identification, simultaneous operation may require distributing cameras across separate USB3 controllers or reducing camera resolution/frequency.

## 2026-06-03 - Switch ZED validation to low-bandwidth three-camera smoke test

### What happened
- User confirmed the ZED cameras are already fixed in the physical fixture, so switching each camera to a known-good USB3 port just to read serial numbers is not realistic for the next step.
- The current strategy changed from physical replug/serial identification first to low-bandwidth three-camera smoke testing first.

### Current conclusion
- Lowering resolution/FPS is the most practical next attempt under the current fixture constraint.
- This does not prove USB2 is acceptable for final operation. If the ZED SDK refuses to open USB2 cameras, the hardware USB topology remains the blocker.
- Because front-up and front-down serials are still unknown, using `serial_number:=0` for both can cause wrong camera selection or duplicate selection.

### What changed
- Restored `b2_ws/src/b2_sensors/config/zed_common.yaml` as the normal baseline:
  - `grab_resolution: HD720`
  - `grab_frame_rate: 30`
  - `pub_frame_rate: 15.0`
  - `point_cloud_freq: 10.0`
- Updated `b2_ws/src/b2_sensors/config/zed_front_up.yaml` and `zed_front_down.yaml` with the temporary low-bandwidth overrides:
  - `grab_resolution: VGA`
  - `grab_frame_rate: 15`
  - `pub_frame_rate: 5.0`
  - `point_cloud_freq: 2.0`
- Rear camera keeps the common baseline because serial `32046726` is on the current USB3 path.
- Updated `b2_ws/src/b2_sensors/launch/zed_all.launch` and `zed_all_test.launch` so rear defaults to known serial `32046726`.
- Updated `b2_ws/src/b2_sensors/docs/sensor_topics.md` with the temporary smoke-test profile and risks.
- Updated `docs/project/PROJECT_STATUS.md` with the new execution order.

### Next step
- Sync the changed launch/config/docs files to the B2 NUC.
- Run the low-bandwidth three-ZED launch from `~/b2_ws`:
  `roslaunch b2_sensors zed_all.launch`
- Watch startup logs carefully for each namespace:
  - `/zed_front_up`
  - `/zed_front_down`
  - `/zed_rear`
- If all three open, run `rostopic list` and frequency checks for image/depth/point cloud topics.
- If only rear opens or the two front nodes select the same camera, stop and switch back to USB topology/serial identification work.

### Risk or blocker
- This is a temporary smoke-test configuration, not the final ZED runtime profile.
- The two USB2 cameras may still fail regardless of lower bandwidth if ZED SDK enforces USB3 for valid operation.

## 2026-06-03 - Front-up ZED auto-open still reports camera not detected

### What happened
- User ran `zed_front_up_test.launch` after switching the front camera configuration to the low-bandwidth profile.
- The wrapper printed frame configuration for `zed_front_up`, then attempted:
  `Opening ZED 2i - LIVE CAMERA with ID 0`.
- ZED SDK repeatedly returned:
  `CAMERA NOT DETECTED`.

### Current conclusion
- The launch file is not scanning for all ZED serial numbers. It opens the `zed_front_up` namespace using `serial_number=0`, which asks the SDK to auto-select a live camera.
- Because `sl::Camera::open()` failed, the wrapper cannot print the front camera serial number or publish topics.
- This result is consistent with the earlier USB topology finding: two ZED cameras are still behind 480M USB2 hub paths, and the SDK may not treat them as usable cameras even at reduced resolution/FPS.

### Next step
- First verify the known rear camera still opens by serial:
  `roslaunch b2_sensors zed_rear_test.launch run_check:=false`
- Then run front-up without the checker noise:
  `roslaunch b2_sensors zed_front_up_test.launch run_check:=false`
- If front-up still reports `CAMERA NOT DETECTED`, treat front serial discovery as blocked by SDK/USB topology, not by ROS topic configuration.

### Risk or blocker
- `serial_number=0` is unreliable with multiple connected ZED cameras and cannot be used as a dependable role-identification method.

## 2026-06-03 - Rear ZED known serial also reports camera not detected

### What happened
- User ran the rear ZED launch with known serial `32046726`.
- The wrapper attempted:
  `Opening ZED 2i - LIVE CAMERA with SN 32046726`.
- ZED SDK repeatedly returned:
  `CAMERA NOT DETECTED`.
- The checker then timed out because image, depth, and point cloud topics never appeared.

### Current conclusion
- Local launch/config review confirms `zed_rear.launch` passes `general/serial_number=32046726` into the wrapper.
- This is no longer only a front-camera auto-detect problem.
- Current priority is to check whether the ZED SDK can still see and own the USB3 camera device at all.

### Next step
- Stop all ZED-related processes and viewers.
- Recheck `lsusb -t` and ZED SDK enumeration before relaunching ROS.
- If `32046726` is not listed by SDK tools or the `5000M` USB path disappears, treat this as a USB/device enumeration issue.

### Risk or blocker
- Repeated failed opens can leave camera/USB state wedged until all ZED processes stop, the USB bus resets, or the camera is power-cycled.

## 2026-06-03 - SDK enumeration fails despite USB device visibility

### What happened
- User stopped possible ZED holders:
  - `pkill -f zed_wrapper_node`
  - `pkill -f ZED_Explorer`
  - `pkill -f ZED_Diagnostic`
- `ps aux | grep -Ei "zed|ZED" | grep -v grep` returned no remaining ZED process.
- `lsusb -t` still showed:
  - one ZED video device at `5000M` on Bus 02 Port 3,
  - two ZED video devices at `480M` behind Bus 01 hubs.
- `lsusb | grep -i "2b03"` still showed six Stereolabs USB interfaces.
- `/usr/local/zed/tools/ZED_Explorer --all` returned:
  `No ZED detected`.
- `dmesg` repeatedly showed:
  `uvcvideo 2-3:1.1: Non-zero status (-71) in video completion handler.`

### Current conclusion
- Linux USB enumeration can still see Stereolabs devices, but ZED SDK cannot enumerate any usable ZED camera.
- Error `-71` is a USB protocol-level failure on the Bus 02 Port 3 ZED video path, so the currently visible `5000M` ZED is not healthy at the SDK/UVC streaming layer.
- Current blocking layer is USB link/firmware/device state/host controller state, not ROS namespace, YAML, topic checker, or serial-number passing.

### Next step
- Do not keep retrying ROS launches until SDK enumeration recovers.
- Reboot the B2 NUC or otherwise power-cycle/re-enumerate the ZED USB devices.
- After reboot, before launching ROS, run:
  - `lsusb -t`
  - `/usr/local/zed/tools/ZED_Explorer --all`
  - `dmesg -T | grep -Ei "zed|2b03|usb|uvc" | tail -80`
- Only retry `zed_rear_test.launch` after SDK tools can list/open the known rear camera.

### Risk or blocker
- If `ZED_Explorer --all` continues to return `No ZED detected` after reboot/power-cycle, the next work item is physical USB3 signal/extension/hub/power debugging or adding a separate USB3 controller path.

## 2026-06-03 - ZED HID serials visible in kernel log

### What happened
- User rechecked USB topology and SDK enumeration.
- `lsusb -t` still showed one ZED video device at `5000M` and two ZED video devices at `480M`.
- `ZED_Explorer --all` still returned `No ZED detected`.
- `dmesg` showed ZED HID interface serial numbers:
  - `35616220` on USB path `1-5.2`
  - `34648604` on USB path `1-6.2`

### Current conclusion
- The front camera serial numbers are likely available from the HID side even though ZED SDK cannot open the cameras.
- Candidate ZED serial set is now:
  - rear: `32046726`
  - front candidates: `35616220`, `34648604`
- Physical role mapping between front-up and front-down is still unverified.
- SDK enumeration remains broken, so these serials alone do not solve the current open failure.

### Next step
- Use `/sys/bus/usb/devices` to record every Stereolabs device path, product, speed, and serial.
- Continue debugging why SDK reports `No ZED detected` despite UVC/HID device visibility.

### Risk or blocker
- HID serial visibility does not guarantee ZED SDK can stream from the corresponding camera, especially while the UVC path reports USB error `-71`.

## 2026-06-03 - Map ZED USB paths to candidate serial numbers

### What happened
- User queried `/sys/bus/usb/devices` for all Stereolabs `2b03` devices.
- Current USB path mapping:
  - `2-3`: `ZED 2i`, serial `OV0001`, speed `5000`
  - `1-3.2`: `ZED-2i HID INTERFACE`, serial `32046726`, speed `12`
  - `1-5.1`: `ZED 2i`, serial `OV0001`, speed `480`
  - `1-5.2`: `ZED-2i HID INTERFACE`, serial `35616220`, speed `12`
  - `1-6.1`: `ZED 2i`, serial `OV0001`, speed `480`
  - `1-6.2`: `ZED-2i HID INTERFACE`, serial `34648604`, speed `12`

### Current conclusion
- ZED video interfaces report generic serial `OV0001`; usable ZED serials appear on the HID interfaces.
- The USB3 video path `2-3` is likely paired with HID path `1-3.2`, which is known rear serial `32046726`.
- The two USB2 camera candidates are:
  - video `1-5.1` + HID `1-5.2` + serial `35616220`
  - video `1-6.1` + HID `1-6.2` + serial `34648604`
- Physical role assignment between front-up and front-down remains unverified.

### Next step
- Keep the candidate serials documented, but do not rely on ROS until `ZED_Explorer --all` can enumerate at least the USB3 camera again.
- Try isolating the USB3 camera in software or hardware, then re-run SDK enumeration.

### Risk or blocker
- Even with candidate serials known, SDK streaming remains blocked while `ZED_Explorer --all` returns `No ZED detected`.

## 2026-06-03 - Isolate rear USB3 ZED but SDK still detects no camera

### What happened
- User temporarily unbound the two USB2 front candidate camera paths:
  - `1-5.1`
  - `1-5.2`
  - `1-6.1`
  - `1-6.2`
- After unbinding, `lsusb -t` showed the USB2 hubs still present but no front ZED video/HID children.
- The USB3 rear video path `2-3` remained at `5000M`, and the rear HID path `1-3.2` remained at `12M`.
- `/usr/local/zed/tools/ZED_Explorer --all` still returned:
  `No ZED detected`.

### Current conclusion
- The two USB2 front cameras are not the only reason for SDK enumeration failure.
- With front cameras isolated, the remaining blocker is the rear USB3 ZED path itself: USB3 video path `2-3`, rear HID `1-3.2`, host controller state, cable/extension, power, or SDK/UVC state.

### Next step
- Try a software unbind/rebind reset of the rear USB3 device path `2-3`.
- If that does not restore SDK enumeration, power-cycle or physically reset the rear ZED USB3 path.

### Risk or blocker
- If `2-3` continues to show UVC `-71` errors after reset/reboot, the issue is likely physical USB3 signal integrity, hub/extension wiring, power, or controller compatibility.

## 2026-06-04 - Deep-read legacy `legged_robot.zip` for field-test support

### What happened
- Re-indexed `F:\B2_drivers\legged_robot.zip` without fully extracting the 5.4GB archive.
- Read the legacy ROS1 entrypoints and key support files:
  - `legged/launch/bootloader.launch`
  - `legged/launch/apps/mapping.launch`
  - `legged/launch/hardwares/bringup.launch`
  - `legged/launch/modules/mapping/lidar_slam_3d_mapping.launch`
  - `lidar_slam_3d/launch/mapping_mid360.launch`
  - `lidar_slam_3d/config/mapping/config_mid_360.yaml`
  - `legged/scripts/hal/sdk.py`
  - `legged/scripts/hal/hal.py`
  - `legged/scripts/server/func_mode_server_handler.py`
  - `legged/scripts/server/lidar_slam_3d_server_handler.py`
  - `legged/src/driver/robot_driver_handler.cpp`
  - `rslidar_sdk/config/config.yaml`
- Added a field-test quick reference to `docs/project/reference_legged_robot_alignment.md`.

### Current conclusion
- The legacy system-level entry is `roslaunch legged bootloader.launch`, but it is too broad for current B2 sensor-stage testing.
- Legacy mapping is service-driven: `sdk.py` calls `hal.py`, then `legged/server/set_func_mode`, then `apps/mapping.launch`, then `lidar_slam_3d_mapping.launch`.
- `sdk.py init()` defaults to navigation mode; mapping scripts should use explicit `init(mode=mapping)`.
- The old robot driver uses private UDP/IP/state-code semantics and must not be copied to Unitree B2.
- The useful part of the old project is its layering: messages, bringup, sensor drivers, mapping/localization servers, and script-facing SDK wrapper.

### Files changed
- `docs/project/reference_legged_robot_alignment.md`
- `docs/project/progress_log.md`

### Next step
- During field testing, answer issues by first identifying the layer: sensor SDK/network, ROS driver launch/config, topic/frame, SLAM/mapping service, or robot motion-control layer.
- Keep B2 current-stage testing on `b2_ws/src/b2_sensors`; do not use legacy `bootloader.launch` as a B2 bringup command.

### Risk or blocker
- The old archive contains build/devel products and multiple unrelated tools, so future debugging should target `legged_robot/legged_ws/src` and avoid treating generated build files as source truth.

## 2026-06-04 - Create WeClaw handoff folder for this session

### What happened
- User requested a separate in-project folder to store this session's modifications and conversation-style records for later remote review through WeClaw.
- Created:
  - `_weclaw_handoff/2026-06-04-legged-robot-field-support/README.md`
  - `_weclaw_handoff/2026-06-04-legged-robot-field-support/conversation_record.md`
  - `_weclaw_handoff/2026-06-04-legged-robot-field-support/change_summary.md`
  - `_weclaw_handoff/2026-06-04-legged-robot-field-support/field_support_notes.md`

### Current conclusion
- The WeClaw handoff folder is now the standalone remote-readable record for the 2026-06-04 legacy `legged_robot.zip` field-support study.
- It is intentionally isolated under `_weclaw_handoff/`, outside `b2_ws/` and outside B2 runtime packages.
- It includes the user request, Codex actions, answer summary, changed-file list, and concise field-test troubleshooting notes.

### Next step
- Use `_weclaw_handoff/2026-06-04-legged-robot-field-support/README.md` as the entry point when checking this session remotely.

### Risk or blocker
- The handoff is a documentation snapshot. If later testing changes the active plan or reveals new hardware evidence, append a new dated handoff or update the project status/progress docs.

## 2026-06-04 - Move WeClaw handoff outside project docs for B2 isolation

### What happened
- User clarified that the WeClaw archive must stay isolated from the B2 driver work and must not cross-contaminate runtime/project files.
- Moved the session archive from `docs/weclaw_handoff/2026-06-04-legged-robot-field-support/` to `_weclaw_handoff/2026-06-04-legged-robot-field-support/`.
- Removed the now-empty `docs/weclaw_handoff/` directory.
- Updated internal handoff paths and this progress log to point to `_weclaw_handoff/`.

### Current conclusion
- The remote-review archive is now separated from `b2_ws/`, B2 runtime packages, and `docs/project/`.
- `_weclaw_handoff/` is a documentation-only archive and should be treated as read-only context for WeClaw review.

### Next step
- For remote review, open `_weclaw_handoff/2026-06-04-legged-robot-field-support/README.md`.

### Risk or blocker
- Do not source, copy, or execute anything from `_weclaw_handoff/` as part of B2 driver bringup. It is not runtime input.

## 2026-06-05 - ZED USB2 hard block confirmed; launch forwarding bug fixed

### What happened

- NUC reboot resolved earlier UVC `-71` error. `ZED_Explorer --all` now shows rear camera `32046726` as "Camera Available".
- Tested front candidate serials with explicit command-line args:
  - `roslaunch b2_sensors zed_front_up.launch zed_serial_number:=35616220` → `CAMERA NOT DETECTED`
  - `roslaunch b2_sensors zed_front_up.launch zed_serial_number:=34648604` → `CAMERA NOT DETECTED`
- Both front cameras are on Bus 01 `480M` USB2 hub paths. ZED SDK v4.2.5 refuses to open ZED 2i depth cameras over USB2, even with VGA resolution and low FPS.
- Discovered that `zed_front_up_test.launch` → `zed_front_up_hardware_test.launch` → `zed_front_up.launch` chain drops the `zed_serial_number` argument. Same bug exists in front-down and rear chains. Fixed all six files.
- User confirmed NUC has only one USB3.0 port. Multi-ZED requires powered USB3 hub or internal header expansion.

### Current conclusion

- ZED multi-camera is blocked on hardware (USB3 port count), not software or config.
- Three serial numbers are documented: rear=`32046726` (confirmed), front candidates `35616220` and `34648604` (physical role unverified).
- Launch forwarding bug is fixed; when hardware is ready, `roslaunch b2_sensors zed_front_up_test.launch zed_serial_number:=...` will correctly pass the serial number.
- Next logical work item: Stage 2 (radar route stabilization) via `b2_tools` package.

### Files changed

- `b2_ws/src/b2_sensors/launch/zed_front_up_test.launch` — added `zed_serial_number` arg + forwarding
- `b2_ws/src/b2_sensors/launch/zed_front_down_test.launch` — added `zed_serial_number` arg + forwarding
- `b2_ws/src/b2_sensors/launch/zed_rear_test.launch` — added `zed_serial_number` arg + forwarding
- `b2_ws/src/b2_sensors/launch/hardwares/zed_front_up_hardware_test.launch` — added arg + forward to base launch
- `b2_ws/src/b2_sensors/launch/hardwares/zed_front_down_hardware_test.launch` — added arg + forward to base launch
- `b2_ws/src/b2_sensors/launch/hardwares/zed_rear_hardware_test.launch` — added arg + forward to base launch
- `b2_ws/src/b2_sensors/docs/sensor_topics.md` — updated ZED sections with USB2 block conclusion, serial mapping table, and USB topology notes
- `docs/project/PROJECT_STATUS.md` — updated date, added ZED USB2 confirmation and launch fix entries, consolidated blocking section
- `docs/project/progress_log.md` — this entry

### Next step

- Stage 2: Create `b2_tools` package for radar route check and application scripts.

### Risk or blocker

- ZED front cameras remain unusable until USB3 hardware expansion is added. No software workaround exists.

## 2026-06-06 - Adopt two-stage B2 mapping strategy

### What happened

- User proposed keeping two mapping paths instead of forcing one architecture too early.
- Reviewed the `legged_robot.zip` mapping structure again:
  - `lidar_slam_3d/config/mapping/config_mid_360.yaml` uses `/livox/lidar` and `/livox/imu`.
  - `legged/config/apps/mapping/mapping.yaml` uses `legged/hardware/lidar/pointcloud/fushion` plus `legged/hardware/imu_body`.
  - `scan_fushion_handler` can add camera-derived wall/line point clouds into the fused cloud path.

### Current conclusion

- B2 should keep two mapping paths:
  - Mapping A: MID360-only mapping for first global SLAM bringup and link debugging.
  - Mapping B: fused-cloud engineering mapping after TF, filtering, and local perception are stable.
- MID360 slanted installation is acceptable for SLAM if TF/extrinsics are correct, but its ground returns must be filtered before being used as obstacle/costmap input.
- Airy is better treated first as a horizontal local-perception sensor, not as the first global SLAM source.
- Visual warning-line/depth-camera point clouds should be optional in Mapping B and should wait until ZED USB3 hardware is resolved.

### What changed

- Updated `docs/superpowers/plans/2026-06-03-b2-ws-engineering-roadmap.md` with Mapping A and Mapping B.

### Next step

- Build `b2_description` and `b2_bringup` TF/radar bringup first.
- Then implement `b2_slam` Mapping A with `/livox/lidar` and `/livox/imu`.
- Implement `b2_perception` ground filtering and fused cloud before enabling Mapping B.

### Risk or blocker

- Do not copy the old `legged_robot` monolithic launch/service lifecycle. It is useful as a structural reference but is too opaque and broad for B2 integration.

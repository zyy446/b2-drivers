# `legged_robot.zip` 参考工程对齐记录

更新时间：2026-05-29

## 阅读范围

参考文件：`F:\B2_drivers\legged_robot.zip`

本次没有全量解压 5.4GB 压缩包，而是直接读取 zip 中的关键 ROS1 工程文件：

- `legged_robot/install.sh`
- `legged_robot/make.sh`
- `legged_robot/legged_ws/src/legged`
- `legged_robot/legged_ws/src/legged_msgs`
- `legged_robot/legged_ws/src/livox_ros_driver2`
- `legged_robot/legged_ws/src/rslidar_sdk`
- `legged_robot/legged_ws/src/lidar_slam_3d`
- `legged_robot/legged_ws/src/point_lio`
- `legged_robot/zed_ws/src/zed-ros-wrapper`

## 总体结构

旧工程是一个完整 ROS1 Noetic 系统集成工程，不是单一驱动包。主要结构如下：

```text
legged_robot/
  install.sh
  make.sh
  legged_ws/
    src/
      legged/
      legged_msgs/
      livox_ros_driver2/
      rslidar_sdk/
      lidar_slam_3d/
      point_lio/
      navigation/
      ros_detection_tracking/
      safety_zone_monitor/
      client/
      temp_camera/
      gas_sensor_tcp_receiver/
      ros_rtsp/
  zed_ws/
    src/
      zed-ros-wrapper/
  cartographer_ws/
  Livox-SDK/
  Livox-SDK2/
```

## 可对齐的工程思想

当前 B2 工程暂定向旧工程对齐，但只对齐工程组织方式：

1. **工作空间层次**
   - 旧工程用 `legged_ws/src` 放核心 ROS 包。
   - B2 工程建议用 `b2_ws/src`，不要把所有代码塞进一个包。

2. **消息服务独立包**
   - 旧工程用 `legged_msgs` 统一定义消息和服务。
   - B2 工程后续应有 `b2_msgs`，用于稳定接口。

3. **核心系统包**
   - 旧工程用 `legged` 管理 driver、bringup、localization、mapping、navigation。
   - B2 工程可用 `b2_bringup`、`b2_sensors`、`b2_driver` 拆开，避免旧工程那种单包过大。

4. **硬件 bringup 统一组合**
   - 旧工程 `legged/launch/hardwares/bringup.launch` 同时启动 TF、雷达、相机、定位、机器人驱动、传感器、视频服务。
   - B2 当前阶段应先做更小的 `b2_sensors/launch/mid360.launch` 和 `b2_sensors/launch/airy.launch`，等单传感器稳定后再组合。

5. **配置文件外置**
   - 旧工程把 IP、端口、frame、topic、频率放在 YAML/JSON/launch 中。
   - B2 工程应继续这样做，不把 IP、topic、frame 写死在代码里。

## 不应照搬的内容

1. **旧机器人本体协议**
   - `legged/src/driver/robot_driver_handler.cpp` 使用旧机器人的私有 UDP/IP/端口/状态码。
   - 这些不适用于 Unitree B2，不能照搬。

2. **一键大启动**
   - 旧 `bringup.launch` 一次启动太多内容。
   - 当前 B2 阶段只启动单个雷达，避免问题混杂。

3. **非当前硬件**
   - Orbbec、RTK、屏幕、继电器、温度相机、气体传感器、语音、巡检客户端不是当前第一阶段。

4. **SLAM/导航依赖**
   - `cartographer_ws`、`point_lio`、`lidar_slam_3d`、`navigation` 先作为后续参考，不进入当前第一阶段。

## MID360 链路

旧工程中 MID360 相关路径主要有两套：

### 原始驱动：`livox_ros_driver2`

关键文件：

- `legged_ws/src/livox_ros_driver2/config/MID360_config.json`
- `legged_ws/src/livox_ros_driver2/launch/msg_MID360.launch`
- `legged_ws/src/livox_ros_driver2/launch/pc2_MID360.launch`
- `legged_ws/src/livox_ros_driver2/launch/rviz_MID360.launch`

`MID360_config.json` 中旧工程示例网络：

```json
"host_net_info": {
  "cmd_data_ip": "192.168.123.90",
  "point_data_ip": "192.168.123.90",
  "imu_data_ip": "192.168.123.90"
},
"lidar_configs": [
  {
    "ip": "192.168.123.114"
  }
]
```

这些 IP 只能作为格式参考，必须替换为当前 B2 工控机和 MID360 的真实 IP。

旧工程 `pc2_MID360.launch` 的关键配置：

- 默认 `xfer_format=0`
- 默认 `publish_freq=20.0`
- 默认 `msg_frame_id=sh_lidar_link`
- 将 Livox 话题 remap 到：
  - `legged/hardware/lidar/pointcloud/raw_pc`
  - `legged/hardware/lidar/pointcloud/raw`
  - `legged/hardware/imu`

B2 对齐建议：

- 第一阶段先不 remap 到复杂命名，先保留官方默认话题确认有数据。
- 跑通后再统一为：
  - `/b2/sensors/mid360/points`
  - `/b2/sensors/mid360/imu`
  - frame：`mid360_link`

### 后续 SLAM：`point_lio` / `lidar_slam_3d`

旧工程 `point_lio/config/mid360.yaml` 使用：

```yaml
common:
    lid_topic:  "/legged/hardware/lidar_body/pointcloud/raw"
    imu_topic:  "/legged/hardware/imu_body"
```

旧工程 `lidar_slam_3d/config/mapping/config_mid_360.yaml` 使用：

```yaml
sensor_topic:
    lidar_topic: "/livox/lidar"
    imu_topic: "/livox/imu"
lidar:
    lidar_sensor_type: Livox_Mid_360
```

这说明旧工程中存在多条历史链路，topic 命名并不完全统一。B2 当前阶段不要急着接 SLAM，先把官方驱动输出和实际话题记录清楚。

## RoboSense / Airy 链路

旧工程使用 `rslidar_sdk`：

关键文件：

- `legged_ws/src/rslidar_sdk/config/config.yaml`
- `legged_ws/src/rslidar_sdk/launch/start.launch`

旧工程 `start.launch` 很简单：

```xml
<node pkg="rslidar_sdk" name="rslidar_sdk_node" type="rslidar_sdk_node" output="screen">
  <param name="config_path" value="$(find rslidar_sdk)/config/config.yaml" />
</node>
```

旧工程 `config.yaml` 关键字段：

```yaml
common:
  msg_source: 1
  send_point_cloud_ros: true

lidar:
  - driver:
      lidar_type: RSHELIOS_16P
      frame_id: /sh_lidar_link
      msop_port: 6699
      difop_port: 7788
      min_distance: 0.45
      max_distance: 200
      use_lidar_clock: false
    ros:
      ros_send_point_cloud_topic: legged/hardware/lidar/pointcloud
```

B2 对齐建议：

- 当前 Airy 不能直接沿用 `RSHELIOS_16P`，必须按实际 Airy 型号查官方支持的 `lidar_type`。
- 第一阶段先用官方默认配置跑通，再统一命名。
- 跑通后建议输出：
  - `/b2/sensors/airy/points`
  - frame：`airy_link`

## ZED 链路

旧工程包含 Stereolabs 官方 `zed-ros-wrapper`。

关键文件：

- `zed_ws/src/zed-ros-wrapper/zed_wrapper/launch/zed.launch`
- `zed_ws/src/zed-ros-wrapper/zed_wrapper/launch/zed2i.launch`
- `zed_ws/src/zed-ros-wrapper/zed_wrapper/params/common.yaml`
- `zed_ws/src/zed-ros-wrapper/zed_wrapper/params/zed2i.yaml`

旧工程 `zed2i.launch` 支持传入：

- `camera_name`
- `camera_model`
- `base_frame`
- `cam_pos_x/y/z`
- `cam_roll/pitch/yaw`

B2 对齐建议：

- ZED 放在雷达之后。
- 多 ZED 必须使用不同 namespace 和 serial。
- 当前先不启用 ZED odom/TF，避免和机器人 TF 冲突。

## 当前 B2 第一阶段对齐方案

当前阶段只做雷达数据流，建议 B2 工程先形成：

```text
b2_ws/src/
  b2_sensors/
    launch/
      mid360.launch
      airy.launch
    config/
      mid360_config.json
      airy_config.yaml
    docs/
      sensor_topics.md
```

第一阶段不要启动：

- `b2_driver`
- Unitree SDK2
- `/cmd_vel`
- `point_lio`
- `lidar_slam_3d`
- `move_base`
- ZED 多相机

## 验收命令模板

每个雷达都按以下方式验收：

```bash
rostopic list
rostopic hz <pointcloud_topic>
rostopic echo -n 1 <pointcloud_topic>/header
rosrun tf tf_echo base_link <sensor_frame>
```

如果当前还没有 TF，则先只验收 topic 和 header：

```bash
rostopic echo -n 1 <pointcloud_topic>/header
```

可视化：

```bash
rviz
```

NoMachine 下 RViz 可能受 OpenGL/远程桌面影响，数据流判断优先以 `rostopic` 为准。

## 2026-06-04 现场测试问答速查

本节用于后续现场测试时快速定位旧工程语义。结论仍然是：`legged_robot.zip` 只作为 ROS1 分层、启动链路和接口组织参考，不作为 B2 的可运行代码或参数来源。

### 旧工程主启动链路

旧工程系统级入口是：

```bash
roslaunch legged bootloader.launch
```

`bootloader.launch` 做三件主要事情：

1. 启动 `func_mode_server_handler.py`，提供 `legged/server/set_func_mode` 服务。
2. 可选启动 RViz。
3. include `legged/launch/hardwares/bringup.launch`，一次性启动硬件、TF、定位、机器人驱动和附属设备。

现场不要把这个入口直接用于 B2 当前阶段。原因是它会同时启动旧机器人驱动、旧 IP/端口、Orbbec、ZED、语音、RTK、气体传感器、视频服务等，问题会混在一起。

### 旧工程建图链路

旧工程建图不是单独执行一个 SLAM launch 就结束，而是通过模式服务间接启动：

```text
sdk.py init(mode=mapping)
  -> hal.initialize(mode=create_map)
  -> hal.switch_mode(create_map)
  -> service: legged/server/set_func_mode
  -> func_mode_server_handler.py
  -> launch apps/mapping.launch
  -> include modules/mapping/lidar_slam_3d_mapping.launch
```

其中 `apps/mapping.launch` 会启动线检测、深度转点云、扫描融合、RTK 定位，并 include `lidar_slam_3d_mapping.launch`。`lidar_slam_3d_mapping.launch` 里真正启动：

- `lidar_slam_3d_handler`
- `lidar_slam_3d_server_handler.py`

保存地图的服务链路是：

```text
func_mode_server_handler.py
  -> legged/localization/lidar_slam_3d/request
  -> lidar_slam_3d_server_handler.py
  -> legged/mapping/write_state/request
  -> lidar_slam_3d save_map.srv
```

如果后续问“为什么 create_map 没保存地图”，要按这条链路逐段检查服务是否存在、请求是否到达、`legged/mapping/map` 是否有 OccupancyGrid、PCD 保存路径是否可写。

### `sdk.py` 和 `hal.py` 的实际角色

`sdk.py` 是脚本层薄封装，给用户脚本调用，例如：

```python
from sdk import *
init(mode=mapping, area="my_map")
create_map("my_map")
uninit()
```

注意：`sdk.py` 的 `init()` 默认模式是 `navigation`，不是 `mapping`。所以建图语义上应显式传 `init(mode=mapping)`；裸 `init(); create_map()` 容易进入导航模式语义。

`hal.py` 是真正的系统抽象层，负责：

- 模式切换：`switch_mode`
- 导航区域切换：`switch_area_strategy`
- 地图加载/保存：`apply_map`、`create_map`
- 初始位姿：`apply_pose_point`
- 速度控制模式切换：`switch_velocity_mode`
- 导航调用：`call_nav_to`
- 暂停、取消、继续等任务控制

### 旧工程传感器话题链路

旧 RoboSense 配置：

- 配置文件：`legged_ws/src/rslidar_sdk/config/config.yaml`
- 启动文件：`legged_ws/src/rslidar_sdk/launch/start.launch`
- 点云输出：`legged/hardware/lidar/pointcloud`
- frame：`/sh_lidar_link`
- 端口：`msop_port=6699`，`difop_port=7788`
- 旧型号：`RSHELIOS_16P`

这些字段只能作为配置格式参考。B2 Airy 已经按当前工程跑通，应以 `b2_ws/src/b2_sensors/config/airy_config.yaml` 和 `/b2/sensors/airy/points` 为准。

旧 MID360 / LiDAR SLAM 配置：

- `lidar_slam_3d/config/mapping/config_mid_360.yaml` 使用 `/livox/lidar` 和 `/livox/imu`
- `legged/config/apps/mapping/mapping.yaml` 使用 `legged/hardware/lidar/pointcloud/fushion` 和 `legged/hardware/imu_body`

这说明旧工程内部存在多条历史话题链路。现场遇到话题不通时，不要只按一个旧 topic 判断，要先确认当前 launch 实际加载的是哪份 YAML。

### 旧机器人驱动不要照搬

旧 `robot_driver_handler.cpp` 通过私有 UDP/IP/状态码控制旧机器人，配置在 `legged/config/drivers/drivers.yaml`：

```yaml
robot_driver:
  mc_ip_address: "192.168.1.103"
  mc_port: 43893
  sc_ip_address: "192.168.1.105"
  sc_port: 3333
```

这些不是 Unitree B2 的 SDK2 接口。B2 后续运动控制必须单独封装 Unitree SDK2，并加安全门、限速、超时停车和急停优先级；当前传感器阶段仍然不运行本体运动示例、不发布 `/cmd_vel`。

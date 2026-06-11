# Field support notes - `legged_robot.zip`

Date: 2026-06-04

## Main rule

Use `legged_robot.zip` as a reference for ROS1 layering and call order. Do not directly run its full bringup on the current B2 project, and do not copy old robot IPs, ports, UDP protocol, or state codes.

## Legacy startup chain

Legacy system entry:

```bash
roslaunch legged bootloader.launch
```

What it starts:

- `func_mode_server_handler.py`
- RViz if enabled
- `legged/launch/hardwares/bringup.launch`

Why not to use it directly for current B2 testing:

- It starts old robot driver logic.
- It starts unrelated old-system devices and services.
- It can mix sensor, robot driver, mapping, visualization, and auxiliary-device failures into one launch.

## Legacy mapping chain

Expected mapping call flow:

```text
sdk.py init(mode=mapping)
  -> hal.initialize(mode=create_map)
  -> hal.switch_mode(create_map)
  -> service: legged/server/set_func_mode
  -> func_mode_server_handler.py
  -> launch apps/mapping.launch
  -> include modules/mapping/lidar_slam_3d_mapping.launch
```

Map save chain:

```text
func_mode_server_handler.py
  -> legged/localization/lidar_slam_3d/request
  -> lidar_slam_3d_server_handler.py
  -> legged/mapping/write_state/request
  -> lidar_slam_3d save_map.srv
```

If map saving fails, check:

- Is `legged/server/set_func_mode` available?
- Is `legged/localization/lidar_slam_3d/request` available?
- Is `legged/mapping/write_state/request` available?
- Does `legged/mapping/map` publish an OccupancyGrid?
- Is the map save path writable?

## `sdk.py` and `hal.py`

`sdk.py` is the script-facing wrapper. Use explicit mapping mode:

```python
from sdk import *
init(mode=mapping, area="my_map")
create_map("my_map")
uninit()
```

Do not rely on bare `init()` for mapping. In the legacy code, `init()` defaults to navigation mode.

`hal.py` is the real system abstraction layer. It performs mode switching, area switching, map load/save, init pose, velocity mode switching, navigation calls, pause, cancel, and resume.

## Sensor notes

Legacy RoboSense:

- Config: `legged_ws/src/rslidar_sdk/config/config.yaml`
- Launch: `legged_ws/src/rslidar_sdk/launch/start.launch`
- Output topic: `legged/hardware/lidar/pointcloud`
- Frame: `/sh_lidar_link`
- Ports: `6699` and `7788`
- Old model value: `RSHELIOS_16P`

For current B2 Airy, use current B2 files and topics instead:

- `b2_ws/src/b2_sensors/config/airy_config.yaml`
- `/b2/sensors/airy/points`
- `airy_link`

Legacy MID360 / SLAM topic inconsistency:

- `lidar_slam_3d/config/mapping/config_mid_360.yaml` uses `/livox/lidar` and `/livox/imu`.
- `legged/config/apps/mapping/mapping.yaml` uses `legged/hardware/lidar/pointcloud/fushion` and `legged/hardware/imu_body`.

When a topic is missing, first identify which launch and YAML are actually loaded.

## Current B2 boundary

Current B2 stage remains sensor data-link verification:

- Use `b2_ws/src/b2_sensors`.
- Do not run B2 SDK motion examples.
- Do not publish `/cmd_vel`.
- Do not make the B2 legs move.
- Keep Unitree SDK2 and motion control for a later safety-gated stage.

## How to ask Codex during field testing

Send:

- The exact command run.
- Full terminal error or the last 80 relevant lines.
- `rostopic list` if ROS is up.
- `rostopic hz <topic>` for the suspected topic.
- `rostopic echo -n 1 <topic>/header` for point cloud or image topics.
- For network sensors, include `ip addr`, `ip route get <sensor_ip>`, and packet checks if available.
- For ZED, include `lsusb -t`, `ZED_Explorer --all`, and recent `dmesg` USB/UVC lines.

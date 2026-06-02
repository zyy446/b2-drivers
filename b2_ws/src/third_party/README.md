# Third-Party Sensor Drivers

This directory stores upstream sensor drivers used by the B2 sensor workspace.

## Pulled Drivers

### Livox MID360

Repository:

```text
https://github.com/Livox-SDK/livox_ros_driver2.git
```

Path:

```text
b2_ws/src/third_party/livox_ros_driver2
```

Current commit:

```text
13eb05e4e6dd7a765b934d0c5fd6236676a57b49
```

Local compatibility patch:

```text
src/comm/pub_handler.cpp
```

The B2 NUC Livox SDK2 headers do not define `LivoxLidarDeviceType::kLivoxLidarTypeMid360s`. For the current MID360 hardware, the local workspace removes that extra `Mid360s` enum check and keeps only `kLivoxLidarTypeMid360`. This patch is present in the transferred workspace/zip; third-party source directories remain git-ignored.

ROS1 build note:

```bash
cd ~/b2_ws/src/third_party/livox_ros_driver2
source /opt/ros/noetic/setup.bash
./build.sh ROS1
```

The official `build.sh ROS1` script copies `package_ROS1.xml` to `package.xml` and runs `catkin_make` from the workspace root.

### RoboSense Airy

Repository:

```text
https://github.com/RoboSense-LiDAR/rslidar_sdk.git
```

Path:

```text
b2_ws/src/third_party/rslidar_sdk
```

Current commit:

```text
78d2abb7f0c21f789a606d584475c631d5118dc3
```

Submodule `src/rs_driver` commit:

```text
4eeadace465023db65a63fc8ef680dfaaca5812c
```

ROS1 build note:

```bash
cd ~/b2_ws
catkin_make -DCMAKE_BUILD_TYPE=Release -DROS_EDITION=ROS1
source devel/setup.bash
```

Airy model note:

```text
rslidar_sdk supports RS-LiDAR-AIRY as lidar_type: RSAIRY
```

## Pending

The project record currently lists two radars and three ZED cameras. If there is a third radar, add its model, official driver repository, commit, config path, and launch command here.

### ZED 2i (Three cameras)

Repository:

```text
https://github.com/stereolabs/zed-ros-wrapper.git
```

Current commit:

```text
6e5ab7d2a109eb8e43b8035363e34334ca48eaa4
```

Submodule `zed-ros-interfaces` commit:

```text
12f55da885dd3f0f68c168d0bccd33c4e892328d
```

Clone note:

```bash
cd ~/b2_ws/src/third_party
git clone --recursive https://github.com/stereolabs/zed-ros-wrapper.git
```

The `--recursive` flag pulls the `zed-ros-interfaces` submodule required for custom messages.

Catkin workspace note:

Keep ZED packages under `b2_ws/src/third_party/zed-ros-wrapper/` directly. Do not create `src/zed_wrapper`, `src/zed_nodelets`, `src/zed_ros`, or `src/zed_interfaces` symlinks, because catkin recursively discovers the original packages and symlinks create duplicate package-name errors.

Prerequisites on B2 robot:

- ZED SDK v4.1 (download from stereolabs.com)
- CUDA (already available on RTX 4070)

Build:

```bash
cd ~/b2_ws
catkin_make -DCMAKE_BUILD_TYPE=Release -DROS_EDITION=ROS1
source devel/setup.bash
```

Camera layout:

| Camera | Namespace | Purpose |
|---|---|---|
| Front-up | `zed_front_up` | Far-range obstacle detection |
| Front-down | `zed_front_down` | Near-ground terrain |
| Rear | `zed_rear` | Rear obstacle / reversing |

Serial numbers are placeholder `0` (auto-detect). Replace in per-camera config files (`b2_sensors/config/zed_front_up.yaml`, etc.) after reading actual serials with `ZED_Explorer` or `lsusb -d 2b03:`.

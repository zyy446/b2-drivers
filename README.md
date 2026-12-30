# b2-drivers

ROS1 sensor bringup for the Unitree B2 quadruped robot: Livox MID360 and
RoboSense Airy LiDARs, ZED stereo cameras, and the topic/frame documentation
needed to reproduce the setup on the B2 industrial PC.

[中文说明](#中文说明)

## Why this exists

Bringing up third-party sensors on a Unitree B2 is mostly undocumented:
which driver versions compile under ROS1 Noetic, how the LiDAR network routes
survive a reboot, which ZED serial maps to which physical mount, and what
topics/frames actually come out. This repository records a working,
field-verified configuration so other B2 owners do not have to rediscover it.

## Status

| Sensor | Driver | Verified |
| --- | --- | --- |
| Livox MID360 | Official `livox_ros_driver2` (ROS1) | Point cloud + IMU |
| RoboSense Airy | Official `rslidar_sdk` | Point cloud |
| ZED stereo cameras | ZED ROS wrapper | Per-camera serial/role/topic checks in progress |

Out of scope for now: Unitree SDK2 motion control, `/cmd_vel`, SLAM,
navigation, and precise extrinsic calibration. Sensor bringup first, on
purpose — no leg motion is commanded by anything in this repo.

## Layout

```text
b2_ws/
  src/
    b2_sensors/            # launch files, configs, sensor topic docs
    third_party/
      livox_ros_driver2/   # upstream Livox driver
      rslidar_sdk/         # upstream RoboSense driver
docs/project/              # project status, overview, progress log
```

## Quick start

On the B2 industrial PC (ROS1 Noetic):

```bash
cd ~/b2_ws
catkin_make
source devel/setup.bash
```

Build the Livox driver with its official ROS1 script first:

```bash
cd ~/b2_ws/src/third_party/livox_ros_driver2
source /opt/ros/noetic/setup.bash
./build.sh ROS1
```

Bring up one sensor at a time:

```bash
roslaunch b2_sensors mid360_test.launch
roslaunch b2_sensors airy_test.launch
# combined radar test
roslaunch b2_sensors radar_bringup_test.launch enable_mid360:=true enable_airy:=false
```

Record every successful test in `src/b2_sensors/docs/sensor_topics.md` —
topic name, frame, rate, and the exact launch used.

## Known issues

- LiDAR network routes on the B2 NUC can be lost after reboot; a
  check/apply script (`b2_tools`) is planned.
- ZED cameras still need per-unit serial-to-mount confirmation before TF
  and extrinsics work starts.

## Roadmap

1. Finish ZED serial/role/topic verification for all mounts.
2. Persist LiDAR routing across reboots.
3. TF tree and extrinsic calibration.
4. SLAM and navigation on top of the verified sensor layer.

## Contributing

Issues and pull requests are welcome, especially from other B2 owners:
driver version notes, topic/frame dumps from your setup, and reboot-routing
fixes. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

MIT — see [LICENSE](LICENSE). Third-party drivers under
`b2_ws/src/third_party/` keep their upstream licenses.

---

## 中文说明

宇树 B2 四足机器人的 ROS1 传感器驱动与数据链路验证仓库：Livox MID360、
RoboSense Airy 双雷达已跑通（点云/IMU 已验证），ZED 相机逐台确认序列号、
物理角色与话题中。当前只做上层传感器，不做本体运动控制、不发 `/cmd_vel`。

快速开始见上方 Quick start；项目状态与推进日志在 `docs/project/`。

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
catkin_make
source devel/setup.bash
```

Airy model note:

```text
rslidar_sdk supports RS-LiDAR-AIRY as lidar_type: RSAIRY
```

## Pending

The project record currently lists two radars: MID360 and Airy. If there is a third radar, add its model, official driver repository, commit, config path, and launch command here.


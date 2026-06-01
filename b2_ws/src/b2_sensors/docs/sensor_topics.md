# B2 Sensor Topics

Update this file every time a sensor is brought up successfully.

## MID360

Status: not tested

Known network:

```text
NUC NoMachine IP: 192.168.123.231
NUC MID360 host IP: 192.168.123.100
MID360 IP: 192.168.123.114
```

Repository:

```text
https://github.com/Livox-SDK/livox_ros_driver2.git
```

Current local path:

```text
b2_ws/src/third_party/livox_ros_driver2
```

Current commit:

```text
13eb05e4e6dd7a765b934d0c5fd6236676a57b49
```

Configuration:

```text
b2_sensors/config/mid360_config.json
```

The current config has `host_net_info` set to `192.168.123.100` and `lidar_configs[0].ip` set to `192.168.123.114`.

Latest issue: MID360 packets were found to target `192.168.123.100`, but after changing Livox host IP to `192.168.123.100`, ROS topics still did not appear. Continue by checking UDP receive ports, process binding, and whether the running launch is using the updated config.

Launch:

```bash
roslaunch b2_sensors mid360.launch
```

Test launch:

```bash
roslaunch b2_sensors mid360_test.launch
```

Record after test:

```text
Driver commit:
PC IP:
MID360 IP:
Point cloud topic:
IMU topic:
Point cloud frame_id:
IMU frame_id:
rostopic hz result:
header sample:
RViz result:
Issues:
```

## RoboSense Airy

Status: not tested

Known network:

```text
Airy IP: 192.168.123.101
NUC NoMachine IP: 192.168.123.231
NUC secondary/MID360 IP: 192.168.123.100
```

Repository:

```text
https://github.com/RoboSense-LiDAR/rslidar_sdk.git
```

Current local path:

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

Airy lidar_type:

```text
RSAIRY
```

Configuration:

```text
b2_sensors/config/airy_config.yaml
```

Launch:

```bash
roslaunch b2_sensors airy.launch
```

Test launch:

```bash
roslaunch b2_sensors airy_test.launch
```

Record after test:

```text
Driver commit:
Airy lidar_type:
MSOP port:
DIFOP port:
Point cloud topic:
Point cloud frame_id:
rostopic hz result:
header sample:
RViz result:
Issues:
```

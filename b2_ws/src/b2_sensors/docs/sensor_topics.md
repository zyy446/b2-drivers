# B2 Sensor Topics

Update this file every time a sensor is brought up successfully.

## MID360

Status: verified ✅

Point cloud topic: `/livox/lidar` (20 Hz, frame_id: `livox_frame`)
IMU topic: `/livox/imu` (200 Hz)

Network:

| Role | IP |
|---|---|
| Host (enp5s0) | `192.168.123.100` |
| MID360 | `192.168.123.114` |

Repository: `https://github.com/Livox-SDK/livox_ros_driver2.git`
Commit: `13eb05e4e6dd7a765b934d0c5fd6236676a57b49`

## RoboSense Airy

Status: verified ✅

Point cloud topic: `/b2/sensors/airy/points` (10 Hz, frame_id: `airy_link`)

Network:

| Role | IP |
|---|---|
| Host (enp5s0) | `192.168.123.100` |
| Airy | `192.168.123.101` |

Repository: `https://github.com/RoboSense-LiDAR/rslidar_sdk.git`
Commit: `78d2abb7f0c21f789a606d584475c631d5118dc3`

## ZED 2i (Front-Up)

Status: not tested

Namespace: `/zed_front_up`
Expected topics:

```text
/zed_front_up/zed_node/left/image_rect_color
/zed_front_up/zed_node/depth/depth_registered
/zed_front_up/zed_node/point_cloud/cloud_registered
/zed_front_up/zed_node/imu/data
```

Serial number: TBD (run `ZED_Explorer` on robot)

## ZED 2i (Front-Down)

Status: not tested

Namespace: `/zed_front_down`

## ZED 2i (Rear)

Status: not tested

Namespace: `/zed_rear`
```

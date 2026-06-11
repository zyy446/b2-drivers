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

Status: blocked — USB2 path, SDK refuses to open

Namespace: `/zed_front_up`
Serial number: `35616220` or `34648604` (candidate, role unverified)

USB path (from `/sys/bus/usb/devices`):

- Video: `1-5.1` or `1-6.1` (480M, USB2 hub)
- HID: `1-5.2` or `1-6.2` (serial revealed in `dmesg`)

Expected topics:

```text
/zed_front_up/zed_node/left/image_rect_color
/zed_front_up/zed_node/depth/depth_registered
/zed_front_up/zed_node/point_cloud/cloud_registered
/zed_front_up/zed_node/imu/data
```

Blocking detail:

- Both front cameras are on Bus 01 `480M` USB2 hub paths.
- `roslaunch b2_sensors zed_front_up.launch zed_serial_number:=35616220` and `:=34648604` both return `CAMERA NOT DETECTED`.
- ZED SDK v4.2.5 does not support ZED 2i depth streaming over USB2; lowering resolution/FPS did not help.
- Resolution requires USB3 hardware path or a powered USB3 hub.

Low-bandwidth smoke-test profile (applied but ineffective on USB2):

- Capture: `VGA` at `15 fps`
- ROS publish rate: `5 Hz`
- Point cloud publish rate: `2 Hz`

## ZED 2i (Front-Down)

Status: blocked — same USB2 limitation as front-up

Namespace: `/zed_front_down`
Serial number: `34648604` or `35616220` (candidate, role unverified)

USB path: same Bus 01 `480M` topology as front-up. All notes above apply.

## ZED 2i (Rear)

Status: verified ✅

Namespace: `/zed_rear`
Serial number: `32046726`
USB path: video `2-3` (5000M), HID `1-3.2`
Point cloud rate from test run: about `9.871 Hz`

Note: `ZED_Explorer --all` resumed detecting rear camera after NUC reboot. The earlier `No ZED detected` state was caused by UVC error `-71` on the USB3 path; reboot cleared it.

## ZED Multi-Camera Summary

| Role | Serial | USB Speed | SDK Status |
|---|---|---|---|
| rear | `32046726` | 5000M (Bus 02) | ✅ working |
| front-up | `35616220` or `34648604` | 480M (Bus 01) | ❌ USB2 blocked |
| front-down | `34648604` or `35616220` | 480M (Bus 01) | ❌ USB2 blocked |

Front-up / front-down physical role assignment is pending hardware USB3 reconnection. The NUC has only one USB3 port; a powered USB3 hub or internal USB3 header cable is required before the two front cameras can be opened and identified.
```

# B2 Sensor Workspace

This workspace is the implementation workspace for the B2 project sensor bringup.

Current scope:

- Livox MID360 driver bringup
- RoboSense Airy driver bringup
- Sensor topic and frame documentation

Out of scope for this stage:

- Unitree B2 SDK2
- Robot motion control
- `/cmd_vel`
- SLAM
- Navigation
- Precise extrinsic calibration

Expected ROS1 layout:

```text
b2_ws/
  src/
    b2_sensors/
    third_party/
      livox_ros_driver2/
      rslidar_sdk/
```

On the B2 industrial PC, copy or clone this workspace and build with ROS1 Noetic:

```bash
cd ~/b2_ws
catkin_make
source devel/setup.bash
```

For Livox MID360, use the official ROS1 build script first:

```bash
cd ~/b2_ws/src/third_party/livox_ros_driver2
source /opt/ros/noetic/setup.bash
./build.sh ROS1
```

Start with one sensor at a time:

```bash
roslaunch b2_sensors mid360.launch
roslaunch b2_sensors airy.launch
```

Preferred first-stage test launches:

```bash
roslaunch b2_sensors mid360_test.launch
roslaunch b2_sensors airy_test.launch
```

The root launch files above wrap the reference-style files under `launch/hardwares/`.
If you need to call the reference-style files directly, use an absolute path:

```bash
roslaunch $(rospack find b2_sensors)/launch/hardwares/mid360_hardware_test.launch
roslaunch $(rospack find b2_sensors)/launch/hardwares/airy_hardware_test.launch
```

Radar-only combined test entry:

```bash
roslaunch b2_sensors radar_bringup_test.launch enable_mid360:=true enable_airy:=false
```

Record every successful test in:

```text
src/b2_sensors/docs/sensor_topics.md
```

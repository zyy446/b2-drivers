# B2 ROS1 Driver Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a ROS1 Noetic engineering project for Unitree B2 that first verifies SDK2 communication and then grows into a complete driver, sensor bringup, SLAM/navigation, and inspection stack.

**Architecture:** Use a catkin workspace with small packages and stable interfaces. `b2_driver` owns Unitree SDK2 communication and safety; `b2_msgs` defines ROS contracts; `b2_bringup` composes launches and TF; sensor, navigation, and task packages are added only after the base robot loop is verified.

**Tech Stack:** Ubuntu 20.04, ROS1 Noetic, catkin, C++14, Python3, Unitree SDK2, Livox MID360 driver, RoboSense Airy driver, ZED ROS wrapper, TF, RViz, rosbag.

---

## 2026-05-29 Priority Update

The current execution order has changed. Do not start with Unitree SDK2 or B2 motion control. The user wants to avoid any legged-motion risk and first complete upper-level sensor driver validation.

Current first stage:

1. Record real system and device connection information.
2. Bring up Livox MID360 official driver and verify point cloud data.
3. Bring up RoboSense Airy official driver and verify point cloud data.
4. Record repositories, commits, launch commands, config files, topics, `frame_id`, `rostopic hz`, and RViz visibility.
5. Bring up ZED cameras after both radars are verified.
6. Defer Unitree SDK2, `/cmd_vel`, SLAM, navigation, and precise extrinsic calibration.

The original Phase 1 SDK2 work remains valid for later, but it is not the current first stage.

## Current Baseline

- Robot: Unitree B2
- Computer: RTX 4070 industrial PC
- Network: WiFi LAN
- ROS: ROS1 Noetic
- SDK: Unitree SDK2, exact version to be confirmed
- LiDARs: Livox MID360, RoboSense Airy
- Cameras: ZED depth cameras
- Sensor extrinsic calibration: deferred; reserve TF/config placeholders only

## Target Workspace Layout

Create the real development workspace on the robot computer:

```text
~/b2_ws/
  src/
    b2_msgs/
    b2_driver/
    b2_bringup/
    b2_sensors/
    b2_navigation/
    b2_tasks/
    third_party/
      unitree_sdk2/
```

Suggested documentation layout in this Windows planning folder:

```text
F:\B2_drivers\
  PROJECT_OVERVIEW.md
  docs/
    hardware_inventory.md
    network_setup.md
    sdk2_verification.md
    ros_interface.md
    sensor_topics.md
    test_log.md
```

## Phase 0 - Record Real System Facts

Success criterion: anyone can reproduce the hardware/network/software baseline from documentation.

- [ ] Create `docs/hardware_inventory.md`.
  - Record B2 serial/model if available.
  - Record industrial PC CPU, GPU RTX4070, RAM, disk, Ubuntu version.
  - Record MID360 model, serial, connection method.
  - Record RoboSense Airy model, serial, connection method.
  - Record each ZED model and USB/GMSL connection method.

- [ ] Create `docs/network_setup.md`.
  - Record WiFi SSID or isolated LAN name.
  - Record robot-side IP, PC-side IP, router/AP IP.
  - Record whether multicast/DDS traffic works on WiFi.
  - Record fallback plan: wired Ethernet if SDK2 discovery/control fails over WiFi.

- [ ] Verify ROS environment.
  - Command:
    ```bash
    rosversion -d
    ```
  - Expected:
    ```text
    noetic
    ```

- [ ] Commit documentation baseline.
  - Command:
    ```bash
    git add PROJECT_OVERVIEW.md docs/hardware_inventory.md docs/network_setup.md
    git commit -m "Document B2 project baseline"
    ```

## Phase 1 - Verify Unitree SDK2 Before Writing ROS Code

Success criterion: SDK2 examples build and can communicate with B2 on the chosen network.

- [ ] Clone SDK2 into the workspace.
  - Path:
    ```text
    ~/b2_ws/src/third_party/unitree_sdk2
    ```
  - Command:
    ```bash
    mkdir -p ~/b2_ws/src/third_party
    cd ~/b2_ws/src/third_party
    git clone https://github.com/unitreerobotics/unitree_sdk2.git
    cd unitree_sdk2
    git rev-parse HEAD
    ```
  - Record the commit hash in `docs/sdk2_verification.md`.

- [ ] Build SDK2 examples.
  - Command:
    ```bash
    cd ~/b2_ws/src/third_party/unitree_sdk2
    mkdir -p build
    cd build
    cmake ..
    make -j$(nproc)
    ```
  - Expected: SDK2 binaries build without compiler errors.

- [ ] Identify network interface name.
  - Command:
    ```bash
    ip addr
    ```
  - Record the active WiFi interface, for example `wlan0`.

- [ ] Run a non-motion or lowest-risk SDK2 status example first.
  - If only motion examples are available, keep B2 supported, powered, and under manual supervision.
  - Do not run low-level motor or stand examples as the first test.

- [ ] Run B2 sport client only after status communication is proven.
  - Reference example:
    ```bash
    cd ~/b2_ws/src/third_party/unitree_sdk2/build
    ./bin/b2_sport_client <network_interface>
    ```
  - Replace `<network_interface>` with the real interface name.

- [ ] Record SDK2 verification.
  - File: `docs/sdk2_verification.md`
  - Include:
    - SDK2 commit hash
    - build command
    - network interface
    - robot IP/network notes
    - exact example command
    - result: connected, failed, or partially connected
    - failure logs if any

## Phase 2 - Create Minimal ROS1 Workspace Skeleton

Success criterion: a clean catkin workspace builds with empty packages.

- [ ] Create packages.
  - Command:
    ```bash
    mkdir -p ~/b2_ws/src
    cd ~/b2_ws/src
    catkin_create_pkg b2_msgs std_msgs geometry_msgs nav_msgs sensor_msgs message_generation message_runtime
    catkin_create_pkg b2_driver roscpp rospy std_msgs geometry_msgs nav_msgs sensor_msgs tf2_ros b2_msgs
    catkin_create_pkg b2_bringup rospy roslaunch tf
    catkin_create_pkg b2_sensors rospy roslaunch sensor_msgs
    catkin_create_pkg b2_navigation rospy roslaunch geometry_msgs nav_msgs sensor_msgs
    catkin_create_pkg b2_tasks rospy std_msgs geometry_msgs b2_msgs
    ```

- [ ] Build empty workspace.
  - Command:
    ```bash
    cd ~/b2_ws
    catkin_make
    source devel/setup.bash
    rospack find b2_driver
    ```
  - Expected: `rospack find b2_driver` prints `~/b2_ws/src/b2_driver`.

- [ ] Commit package skeleton.
  - Command:
    ```bash
    git add src/b2_msgs src/b2_driver src/b2_bringup src/b2_sensors src/b2_navigation src/b2_tasks
    git commit -m "Create B2 ROS1 workspace skeleton"
    ```

## Phase 3 - Define Stable ROS Interfaces

Success criterion: `b2_msgs` builds and all later packages can depend on it.

- [ ] In `~/b2_ws/src/b2_msgs/msg/B2State.msg`, define high-level robot state.
  ```text
  std_msgs/Header header
  uint8 mode
  uint8 gait
  bool standing
  bool estop
  bool sdk_connected
  string detail
  ```

- [ ] In `~/b2_ws/src/b2_msgs/msg/B2Battery.msg`, define battery state.
  ```text
  std_msgs/Header header
  float32 percentage
  float32 voltage
  float32 current
  bool charging
  string detail
  ```

- [ ] In `~/b2_ws/src/b2_msgs/srv/SetMode.srv`, define mode service.
  ```text
  uint8 mode
  ---
  bool success
  string message
  ```

- [ ] In `~/b2_ws/src/b2_msgs/srv/SetGait.srv`, define gait service.
  ```text
  uint8 gait
  ---
  bool success
  string message
  ```

- [ ] In `~/b2_ws/src/b2_msgs/srv/EStop.srv`, define emergency stop service.
  ```text
  bool enable
  ---
  bool success
  string message
  ```

- [ ] Update `b2_msgs/CMakeLists.txt`.
  - Add message and service generation for the files above.

- [ ] Build and inspect generated messages.
  - Command:
    ```bash
    cd ~/b2_ws
    catkin_make
    source devel/setup.bash
    rosmsg show b2_msgs/B2State
    rossrv show b2_msgs/EStop
    ```

- [ ] Document interface contract in `docs/ros_interface.md`.
  - Include topics:
    - `/cmd_vel`
    - `/b2/state`
    - `/b2/battery`
    - `/b2/odom`
    - `/b2/imu`
  - Include services:
    - `/b2/set_mode`
    - `/b2/set_gait`
    - `/b2/estop`

## Phase 4 - Implement `b2_driver` in Simulation-Safe Stub Mode

Success criterion: ROS API works without the real robot.

- [ ] Create `~/b2_ws/src/b2_driver/config/driver.yaml`.
  ```yaml
  b2_driver:
    network_interface: "wlan0"
    control_rate_hz: 50
    cmd_timeout_s: 0.5
    max_linear_x: 0.2
    max_linear_y: 0.1
    max_angular_z: 0.3
    sdk_enabled: false
  ```

- [ ] Create `~/b2_ws/src/b2_driver/src/b2_driver_node.cpp`.
  - Responsibilities:
    - Subscribe `/cmd_vel`.
    - Clamp velocity.
    - Stop if command timeout exceeds `cmd_timeout_s`.
    - Publish `/b2/state` and `/b2/battery`.
    - Provide `/b2/estop`, `/b2/set_mode`, `/b2/set_gait`.
    - In `sdk_enabled: false`, print what would be sent to B2 but do not call SDK2.

- [ ] Create `~/b2_ws/src/b2_driver/launch/b2_driver.launch`.
  ```xml
  <launch>
    <node pkg="b2_driver" type="b2_driver_node" name="b2_driver" output="screen">
      <rosparam file="$(find b2_driver)/config/driver.yaml" command="load" />
    </node>
  </launch>
  ```

- [ ] Build and run stub driver.
  - Command:
    ```bash
    cd ~/b2_ws
    catkin_make
    source devel/setup.bash
    roslaunch b2_driver b2_driver.launch
    ```

- [ ] In another terminal, test ROS API.
  - Commands:
    ```bash
    rostopic echo /b2/state
    rostopic pub -1 /cmd_vel geometry_msgs/Twist '{linear: {x: 0.1, y: 0.0, z: 0.0}, angular: {x: 0.0, y: 0.0, z: 0.1}}'
    rosservice call /b2/estop "enable: true"
    ```
  - Expected:
    - `/b2/state` publishes.
    - `/cmd_vel` is received and clamped.
    - estop blocks motion output.

## Phase 5 - Connect `b2_driver` to Unitree SDK2

Success criterion: the ROS node can read B2 state and send low-speed commands through SDK2.

- [ ] Add SDK2 include/library paths to `b2_driver/CMakeLists.txt`.
  - Keep SDK2 under `third_party/unitree_sdk2`.
  - Link only what `b2_driver_node` needs.

- [ ] Wrap SDK2 calls behind a small adapter.
  - Create:
    ```text
    ~/b2_ws/src/b2_driver/include/b2_driver/unitree_sdk2_adapter.hpp
    ~/b2_ws/src/b2_driver/src/unitree_sdk2_adapter.cpp
    ```
  - Adapter responsibilities:
    - initialize SDK2 with network interface
    - read state
    - send zero velocity
    - send clamped velocity
    - trigger stand/down/estop only after manually verified

- [ ] Keep ROS logic separate from SDK logic.
  - `b2_driver_node.cpp` owns ROS topics, services, timeout, limits.
  - `unitree_sdk2_adapter.cpp` owns only Unitree SDK2 calls.

- [ ] Enable SDK mode.
  - Edit `driver.yaml`:
    ```yaml
    sdk_enabled: true
    network_interface: "<real_wifi_interface>"
    ```

- [ ] Test read-only state first.
  - Launch:
    ```bash
    roslaunch b2_driver b2_driver.launch
    rostopic echo /b2/state
    ```
  - Do not publish `/cmd_vel` until state is stable.

- [ ] Test zero command and timeout stop.
  - Command:
    ```bash
    rostopic pub -r 5 /cmd_vel geometry_msgs/Twist '{}'
    ```
  - Stop publisher and confirm driver sends zero command after timeout.

- [ ] Test low-speed motion under supervision.
  - Command:
    ```bash
    rostopic pub -r 5 /cmd_vel geometry_msgs/Twist '{linear: {x: 0.05, y: 0.0, z: 0.0}, angular: {x: 0.0, y: 0.0, z: 0.0}}'
    ```
  - Manual operator must hold remote controller ready.

## Phase 6 - Add Basic Bringup and Placeholder TF

Success criterion: one launch starts the B2 driver and a consistent TF skeleton.

- [ ] Create `~/b2_ws/src/b2_bringup/launch/base.launch`.
  - Include `b2_driver.launch`.
  - Publish placeholder static TF:
    - `base_link -> mid360_link`
    - `base_link -> airy_link`
    - `base_link -> zed_front_link`
    - `base_link -> zed_left_link`
    - `base_link -> zed_right_link`

- [ ] Use placeholder values clearly marked as rough.
  - Do not claim calibrated extrinsics.
  - Use comments in launch file saying values must be replaced after calibration.

- [ ] Verify TF tree.
  - Command:
    ```bash
    roslaunch b2_bringup base.launch
    rosrun tf view_frames
    ```
  - Expected: generated frame graph includes all placeholder sensor frames.

## Phase 7 - Bring Up Sensors One at a Time

Success criterion: each sensor publishes stable ROS topics independently.

- [ ] MID360 first.
  - Add or clone Livox ROS driver under `b2_sensors` or `third_party`.
  - Expected topics:
    - `/mid360/points`
    - `/mid360/imu` if available
  - Verify:
    ```bash
    rostopic hz /mid360/points
    rostopic echo -n 1 /mid360/points/header
    ```

- [ ] RoboSense Airy second.
  - Use RoboSense ROS1 driver/config.
  - Expected topic:
    - `/airy/points`
  - Verify:
    ```bash
    rostopic hz /airy/points
    rostopic echo -n 1 /airy/points/header
    ```

- [ ] ZED cameras one by one.
  - Use ZED ROS wrapper.
  - Give each camera a unique namespace, for example:
    - `/zed_front`
    - `/zed_left`
    - `/zed_right`
  - Verify:
    ```bash
    rostopic hz /zed_front/zed_node/left/image_rect_color
    rostopic hz /zed_front/zed_node/depth/depth_registered
    ```

- [ ] Create `docs/sensor_topics.md`.
  - Record final topic names, frame IDs, publish frequencies, and known issues.

## Phase 8 - Sensor Combined Bringup

Success criterion: B2 driver, TF, MID360, Airy, and ZED can run together without topic/frame conflicts.

- [ ] Create `~/b2_ws/src/b2_bringup/launch/sensors.launch`.
  - Include only sensor drivers and static TF.

- [ ] Create `~/b2_ws/src/b2_bringup/launch/full_hardware.launch`.
  - Include:
    - `base.launch`
    - `sensors.launch`

- [ ] Run combined bringup.
  - Command:
    ```bash
    roslaunch b2_bringup full_hardware.launch
    rostopic list
    rosrun tf tf_monitor
    ```

- [ ] Record CPU/GPU/network load.
  - Command:
    ```bash
    top
    nvidia-smi
    iftop
    ```
  - If `iftop` is absent, use `ip -s link`.

## Phase 9 - Mapping With MID360 Only

Success criterion: save a usable first map using a single lidar.

- [ ] Do not use both lidars initially.
- [ ] Choose a mapping stack:
  - Start with the MID360 path from the reference project if it builds.
  - Alternative: use a known MID360-compatible LIO/SLAM package already validated on ROS1 Noetic.

- [ ] Create `b2_navigation/launch/mapping_mid360.launch`.
  - Input topic: `/mid360/points`
  - IMU topic: `/mid360/imu` if used
  - Base frame: `base_link`
  - Odom frame: `odom`
  - Map frame: `map`

- [ ] Verify map/odom/base chain.
  - Commands:
    ```bash
    rosrun tf tf_echo map odom
    rosrun tf tf_echo odom base_link
    ```

- [ ] Save test bag.
  - Command:
    ```bash
    rosbag record -O mid360_mapping_test.bag /mid360/points /tf /tf_static /b2/state /b2/odom /b2/imu
    ```

## Phase 10 - Localization and Navigation

Success criterion: B2 can receive a navigation goal and convert planner output to safe `/cmd_vel`.

- [ ] Add map server and localization launch.
- [ ] Add move_base configuration.
- [ ] Start with conservative velocity limits matching `b2_driver/config/driver.yaml`.
- [ ] Verify planner output without robot motion first.
  - Set `sdk_enabled: false`.
  - Confirm move_base publishes `/cmd_vel`.

- [ ] Enable SDK only after dry-run is correct.
- [ ] Test short straight-line goal under supervision.
- [ ] Record results in `docs/test_log.md`.

## Phase 11 - Dynamic Obstacle Detection

Success criterion: publish obstacle information without changing robot control yet.

- [ ] Start from point cloud ROI filtering.
- [ ] Use only one lidar first.
- [ ] Publish:
  - `/b2/perception/obstacles`
  - RViz marker topic
- [ ] Do not feed obstacle output into navigation until visualization looks correct.

## Phase 12 - Inspection Task Layer

Success criterion: run a simple route made of named waypoints and collect logs.

- [ ] Create `b2_tasks` waypoint file.
- [ ] Implement task state machine:
  - idle
  - navigating
  - arrived
  - capture
  - finished
  - error
- [ ] Record robot state, battery, selected sensor snapshots, and navigation result.

## Phase 13 - Calibration and Refinement

Success criterion: replace placeholder TF with measured extrinsics and document the method.

- [ ] Measure rough physical offsets.
- [ ] Run lidar/camera calibration workflow.
- [ ] Update static TF values.
- [ ] Validate point clouds align with robot motion and map.
- [ ] Record calibrated values in `docs/sensor_topics.md` or a dedicated `docs/extrinsics.md`.

## Non-Negotiable Safety Rules

- Never test motion without a human holding the remote controller.
- Keep default velocity limits low.
- Always implement command timeout before sending real motion.
- Always make estop block motion in software.
- Never run low-level SDK examples before high-level SDK communication is understood.
- Do not mix SLAM/navigation debugging with first-time SDK motion debugging.

## Recommended Commit Boundaries

1. `Document B2 project baseline`
2. `Record SDK2 verification`
3. `Create B2 ROS1 workspace skeleton`
4. `Add B2 ROS message and service interfaces`
5. `Add stub B2 driver node`
6. `Connect B2 driver to Unitree SDK2`
7. `Add B2 bringup and placeholder TF`
8. `Add MID360 sensor launch`
9. `Add RoboSense Airy sensor launch`
10. `Add ZED camera launch`
11. `Add combined hardware bringup`
12. `Add MID360 mapping launch`
13. `Add navigation dry-run configuration`

## Immediate Next Step

Start with Phase 0 and Phase 1 only:

1. Record actual hardware and network facts.
2. Clone and build `unitree_sdk2`.
3. Prove SDK2 can communicate with B2 over the chosen WiFi LAN.

Do not create the full ROS driver until SDK2 communication is verified.

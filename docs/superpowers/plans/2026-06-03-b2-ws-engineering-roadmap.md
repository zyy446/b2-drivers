# B2 Workspace Engineering Roadmap Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Grow `b2_ws` from a verified sensor-driver workspace into a maintainable ROS1 Noetic B2 engineering project without breaking the currently working sensor bringup.

**Architecture:** Keep `b2_sensors` as the current stable sensor package, then add small packages around it only when each stage needs them. Use `legged_robot.zip` as a reference for package layering, launch/config/script organization, and algorithm separation, but do not copy its old robot protocol, IP addresses, ports, or one-shot full bringup behavior.

**Tech Stack:** Ubuntu 20.04, ROS1 Noetic, catkin, C++14, Python3, Livox MID360 `livox_ros_driver2`, RoboSense Airy `rslidar_sdk`, Stereolabs ZED ROS wrapper, TF, RViz, rosbag, later Unitree SDK2.

---

## Non-Frozen Planning Rule

This roadmap is the current execution guide, not a frozen architecture contract. After every real B2 NUC test, update `docs/project/PROJECT_STATUS.md` and `docs/project/progress_log.md`; if a test invalidates a directory, package, launch, or config decision here, revise this roadmap before changing code.

## Current Boundary

- Current owner of sensor launch/config/check scripts: `b2_ws/src/b2_sensors`.
- Current owner of third-party upstream source: `b2_ws/src/third_party`.
- Current owner of future hardware composition: `b2_bringup`, not `b2_sensors`.
- Current owner of future robot motion access: `b2_driver`, not `b2_sensors`.
- Current owner of future `/cmd_vel` gating: `b2_safety`, not `b2_driver` alone.
- Current stage must not publish `/cmd_vel`, run B2 SDK motion examples, or start navigation closed loop.

## Reference Project Lessons

`legged_robot.zip` is useful as a ROS1 system-integration reference:

- It separates message contracts, hardware bringup, sensor drivers, localization, navigation, and task code.
- It keeps many IP/topic/frame/frequency values in config and launch files rather than hard-coding them in algorithms.
- It contains separate algorithm packages such as `point_lio`, `lidar_slam_3d`, `navigation`, and `safety_zone_monitor`.
- Its `launch/hardwares`, `launch/modules`, and `launch/apps` pattern is useful, but its large `bringup.launch` starts too much for the current B2 debugging stage.
- Its mapping structure suggests two B2 mapping paths: a minimal MID360-only path for first SLAM bringup, and a later fused-cloud engineering path after TF, filtering, and local perception are stable.

Do not copy:

- Old robot private UDP protocol, status codes, IPs, ports, or driver nodes.
- Orbbec, RTK, gas sensor, voice, screen, relay, and patrol-client modules during the current sensor-driver phase.
- One-command full hardware bringup before each individual sensor and safety layer is independently verified.
- Hidden service-driven lifecycle behavior that starts many launch files at once, swallows exceptions, or makes failures hard to isolate.

## Target Workspace Layout

The intended long-term layout is:

```text
b2_ws/
  src/
    b2_msgs/
    b2_description/
    b2_sensors/
    b2_bringup/
    b2_tools/
    b2_perception/
    b2_slam/
    b2_navigation/
    b2_driver/
    b2_safety/
    b2_tasks/
    third_party/
      livox_ros_driver2/
      rslidar_sdk/
      zed-ros-wrapper/
      unitree_sdk2/
```

Package responsibilities:

- `b2_msgs`: stable ROS msg/srv/action contracts for robot state, safety, tasks, and future perception outputs.
- `b2_description`: URDF, meshes, frame naming, and static TF placeholders; rough values must be marked as uncalibrated.
- `b2_sensors`: sensor driver wrappers, sensor config, single-sensor test launch files, checker scripts, and sensor RViz views.
- `b2_bringup`: composition launch files that include already-verified packages without adding new logic.
- `b2_tools`: operator scripts for route checks, route application, ROS graph checks, stale process checks, and rosbag recording.
- `b2_perception`: C++ point cloud filtering, ROI extraction, obstacle markers, and later obstacle messages.
- `b2_slam`: wrapper launch/config for selected SLAM packages; do not fork algorithm code unless integration requires a small patch.
- `b2_navigation`: localization, costmaps, planners, and dry-run navigation configuration.
- `b2_driver`: Unitree SDK2 ROS1 wrapper for B2 state and later low-speed commands.
- `b2_safety`: `/cmd_vel` safety gate, velocity limits, timeout stop, and emergency-stop priority.
- `b2_tasks`: patrol or inspection state machines after navigation is safe.
- `third_party`: upstream source trees and pinned driver versions.

## Configuration Layout

Keep hardware facts and operational limits in config files:

```text
b2_sensors/config/
  mid360_config.json
  airy_config.yaml
  zed_common.yaml
  zed_front_up.yaml
  zed_front_down.yaml
  zed_rear.yaml

b2_description/config/
  frame_names.yaml
  static_transforms.yaml

b2_tools/config/
  sensor_routes.yaml

b2_perception/config/
  pointcloud_filter.yaml
  obstacle_roi.yaml

b2_slam/config/
  mid360_mapping.yaml
  fused_cloud_mapping.yaml

b2_navigation/config/
  costmap_common.yaml
  local_costmap.yaml
  global_costmap.yaml
  move_base.yaml

b2_driver/config/
  unitree_sdk2.yaml
  velocity_limits.yaml

b2_safety/config/
  safety_gate.yaml
```

Rules:

- IPs, ports, serial numbers, topics, frame IDs, and limits belong in config or launch arguments.
- C++ and Python nodes should read ROS parameters instead of hard-coding robot-specific values.
- ZED named roles must use verified serial numbers once multiple cameras are connected.
- MID360 and Airy routes must treat `enp5s0=192.168.123.100` as the current radar-side link unless live B2 NUC checks disprove it.

## Launch Layout

Use three layers:

```text
b2_sensors/launch/
  mid360.launch
  mid360_test.launch
  airy.launch
  airy_test.launch
  zed_rear.launch
  zed_rear_test.launch
  zed_front_up.launch
  zed_front_up_test.launch
  zed_front_down.launch
  zed_front_down_test.launch

b2_bringup/launch/
  sensors_radar.launch
  sensors_zed.launch
  sensors_all.launch
  mapping_mid360.launch
  mapping_fused_cloud.launch
  navigation_dryrun.launch
  full_stack.launch

b2_safety/launch/
  safety_gate.launch
```

Rules:

- `*_test.launch` may start checker nodes.
- Formal launch files should start only runtime nodes and required parameters.
- `full_stack.launch` must not exist until sensors, TF, safety gate, driver dry-run, and navigation dry-run are individually verified.

## Script Layout

Separate test helpers from operator tools:

```text
b2_sensors/scripts/
  radar_topic_check.py
  zed_topic_check.py

b2_tools/scripts/
  check_routes.sh
  apply_sensor_routes.sh
  check_ros_graph.sh
  kill_stale_zed.sh
  record_sensor_bag.sh

b2_safety/scripts/
  cmd_vel_watchdog_test.py
```

Rules:

- Sensor checker scripts stay with `b2_sensors`.
- Route, bag, stale-process, and ROS graph scripts belong in `b2_tools`.
- Safety behavior tests belong in `b2_safety`.
- Windows-side Python validation should use conda env `Codex`; Ubuntu ROS validation should use the B2 NUC ROS1 environment.

## C++ Algorithm Layout

Do not put perception, SLAM, navigation, or safety C++ nodes inside `b2_sensors`.

First C++ package:

```text
b2_perception/
  include/b2_perception/
  src/
    pointcloud_filter_node.cpp
    obstacle_roi_node.cpp
    ground_filter_node.cpp
  config/
    pointcloud_filter.yaml
    obstacle_roi.yaml
  launch/
    pointcloud_filter.launch
    obstacle_roi.launch
```

Safety package before real motion:

```text
b2_safety/
  src/
    cmd_vel_safety_gate_node.cpp
  config/
    safety_gate.yaml
  launch/
    safety_gate.launch
```

Rules:

- `b2_perception` may subscribe to point clouds and publish filtered clouds or visualization markers.
- `b2_safety` must exist and pass tests before any navigation output reaches the future B2 driver.
- `b2_driver` should not directly trust planner output; planner output must go through `b2_safety`.

## Execution Stages

### Stage 0 - Preserve Current Sensor Baseline

Success criteria:

- Existing MID360 and Airy launch entries still work on the B2 NUC after route correction.
- Existing ZED single-camera launch entries remain available.
- No package is moved or renamed.

Tasks:

- [ ] Keep `b2_ws/src/b2_sensors` as the only active local package until ZED roles are clarified.
- [ ] Keep third-party drivers under `b2_ws/src/third_party`.
- [ ] Record every real B2 NUC test in `docs/project/progress_log.md`.

### Stage 1 - Finish ZED Role Assignment

Success criteria:

- Rear, front-up, and front-down ZED cameras each have verified serial numbers.
- Each named launch publishes image, depth, point cloud, and IMU topics.
- `b2_sensors/docs/sensor_topics.md` records topic names, frame IDs, frequencies, and serial-role mapping.

Tasks:

- [ ] Test `zed_rear_test.launch` with serial `32046726`, which user inspection identified as the rear camera.
- [ ] Identify the true front-up serial by launching one camera role at a time and viewing the image.
- [ ] Identify the true front-down serial by the same method.
- [ ] Update only the matching `zed_*.yaml`, `zed_*.launch`, and `sensor_topics.md` files after each role is confirmed.

### Stage 2 - Stabilize Radar Routes

Success criteria:

- MID360 and Airy still work after B2 NUC reboot without manually retyping route commands, or the route application script is a documented required startup step.
- A route check script clearly reports whether radar traffic is expected to use `enp5s0` with source `192.168.123.100`.

Tasks:

- [ ] Create `b2_tools` package only after ZED role assignment is stable or route instability blocks testing.
- [ ] Add `b2_tools/config/sensor_routes.yaml` with current radar host route facts.
- [ ] Add `b2_tools/scripts/check_routes.sh`.
- [ ] Add `b2_tools/scripts/apply_sensor_routes.sh`.
- [ ] Document whether routes are persistent through NetworkManager, netplan, or an explicit startup script.

Current known route commands:

```bash
sudo ip route replace 192.168.123.114/32 dev enp5s0 src 192.168.123.100
sudo ip route replace 192.168.123.101/32 dev enp5s0 src 192.168.123.100
```

### Stage 3 - Add Bringup and Description Packages

Success criteria:

- `b2_bringup` can compose verified sensor launch files without changing sensor package behavior.
- `b2_description` can publish a rough, clearly uncalibrated TF skeleton.

Tasks:

- [ ] Create `b2_description` with frame-name and static-transform config.
- [ ] Create `b2_bringup` with radar-only, ZED-only, and all-sensor launch entries.
- [ ] Do not add `full_stack.launch` yet.
- [ ] Verify with `rostopic list`, `rosrun tf view_frames`, and RViz.

### Stage 4 - Add Perception Package

Success criteria:

- A C++ node can subscribe to one verified point cloud topic, publish a filtered cloud or marker output, and run from rosbag or live data.
- No navigation or B2 motion depends on perception output yet.

Tasks:

- [ ] Create `b2_perception`.
- [ ] Add a minimal point cloud filter node.
- [ ] Add a launch file for MID360 input first.
- [ ] Verify with a short rosbag before live combined bringup.

### Stage 5 - Add SLAM Wrapper

Success criteria:

- One MID360-only mapping launch runs with a documented input topic and frame chain.
- One fused-cloud mapping path is specified for engineering use, but remains disabled until TF, point-cloud filtering, and local perception outputs are verified.
- Algorithm integration stays in wrapper config unless a small compatibility patch is unavoidable.

Tasks:

- [ ] Compare `point_lio` and `lidar_slam_3d` against the actual MID360 topics and IMU availability.
- [ ] Create Mapping A: MID360-only wrapper launch/config using `/livox/lidar` and `/livox/imu`; this path is for link bringup and reproducible debugging.
- [ ] Create Mapping B design notes: fused-cloud wrapper launch/config using filtered output from `b2_perception`; this path is the later engineering mapping path.
- [ ] Keep visual warning-line/depth-camera point clouds optional in Mapping B; do not depend on them while ZED USB3 hardware remains unresolved.
- [ ] Save a short mapping bag for each mapping path and record results.

Mapping strategy:

```text
Mapping A - MID360-only
  Goal: first global-map link bringup and SLAM sanity check.
  Inputs: /livox/lidar, /livox/imu.
  Expected use: baseline mapping, fast diagnosis, algorithm integration.

Mapping B - fused-cloud engineering path
  Goal: production-style mapping after perception is stable.
  Inputs: filtered/fused cloud from b2_perception, plus suitable IMU/odom.
  Optional inputs: visual warning-line/depth-derived cloud after ZED and semantic pipeline are stable.
  Rule: fused cloud must be ground-filtered and frame-consistent before it is trusted for occupancy or obstacle layers.
```

### Stage 6 - Add SDK2 Driver in Read-Only Then Stub Mode

Success criteria:

- `b2_driver` can read or represent B2 state without sending motion.
- Stub mode can receive `/cmd_vel` but does not call Unitree SDK2 motion APIs.

Tasks:

- [ ] Clone or place `unitree_sdk2` under `third_party/unitree_sdk2`.
- [ ] Build SDK2 examples but do not run motion examples first.
- [ ] Create `b2_driver` with read-only state publishing.
- [ ] Add stub mode for future command handling.

### Stage 7 - Add Safety Gate Before Motion

Success criteria:

- `b2_safety` clamps velocity, enforces timeout stop, and gives emergency stop priority.
- Navigation dry-run output can be observed without reaching real B2 motion.

Tasks:

- [ ] Create `b2_safety`.
- [ ] Add `cmd_vel_safety_gate_node.cpp`.
- [ ] Test with synthetic `geometry_msgs/Twist` publishers.
- [ ] Only after this passes may future navigation output be routed toward `b2_driver`.

### Stage 8 - Navigation Dry Run

Success criteria:

- A planner can publish candidate velocity commands in dry-run mode.
- Safety gate behavior is visible.
- B2 does not move.

Tasks:

- [ ] Create `b2_navigation` config and launch files.
- [ ] Use low speed limits matching `b2_safety/config/safety_gate.yaml`.
- [ ] Verify planner output and safety gate output separately.

### Stage 9 - Supervised Low-Speed Motion

Success criteria:

- Read-only SDK2 state is stable.
- Safety gate is active.
- A human operator holds the remote controller and can take over.
- Only low-speed, short-duration commands are tested.

Tasks:

- [ ] Enable SDK2 command path only after Stage 7 and Stage 8 pass.
- [ ] Test zero command and timeout stop.
- [ ] Test low-speed straight command under supervision.
- [ ] Record the exact command, environment, operator setup, and result.

### Stage 10 - Task Layer

Success criteria:

- Patrol or inspection task logic uses navigation and sensing outputs that are already verified.
- Task failures do not bypass the safety gate.

Tasks:

- [ ] Create `b2_tasks` only after navigation is reliable.
- [ ] Add waypoint/state-machine logic.
- [ ] Record task logs, sensor snapshots, and navigation results.

## Immediate Next Work

Start with Stage 1 unless radar route instability blocks it:

1. Keep current `b2_sensors` structure unchanged.
2. Test `zed_rear_test.launch` for serial `32046726`.
3. Identify front-up and front-down serials one at a time.
4. Update `sensor_topics.md`, `docs/project/PROJECT_STATUS.md`, and `docs/project/progress_log.md` after each confirmed role.
5. If reboot or network instability interrupts testing, switch temporarily to Stage 2 and make the radar route check/application workflow explicit.

## Completion Evidence for Each Stage

Each stage should end with:

- Exact command run on B2 NUC.
- Topic list or service list evidence where relevant.
- `rostopic hz` or checker output where relevant.
- RViz or image-view confirmation when visual data matters.
- Files changed on Windows.
- Files copied or required to be copied to the B2 NUC.
- Open risks and the next single concrete step.

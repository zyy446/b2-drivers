#!/bin/bash
set -e

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
WS_DIR="$SCRIPT_DIR/b2_ws"
SRC_DIR="$WS_DIR/src"

echo "=== B2 workspace init ==="
echo "workspace: $WS_DIR"

# ---- 0. Workspace structure ----
if [ ! -d "$SRC_DIR" ]; then
    ZIP_PATH="$SCRIPT_DIR/b2_ws.zip"
    echo "[0/6] b2_ws/src is missing; trying to restore from b2_ws.zip..."
    if [ ! -f "$ZIP_PATH" ]; then
        echo "[ERROR] Missing $SRC_DIR and missing $ZIP_PATH"
        echo "Put b2_ws.zip under $SCRIPT_DIR or extract the workspace manually."
        exit 1
    fi
    if ! command -v unzip >/dev/null 2>&1; then
        echo "[ERROR] unzip is not installed; cannot extract $ZIP_PATH"
        echo "Install it first: sudo apt install unzip"
        exit 1
    fi
    unzip -oq "$ZIP_PATH" -d "$SCRIPT_DIR"
    if [ ! -d "$SRC_DIR" ]; then
        echo "[ERROR] Still missing $SRC_DIR after extraction; check b2_ws.zip layout."
        exit 1
    fi
    echo "  -> restored $SRC_DIR"
fi

# ---- 1. ROS ----
if [ -z "$ROS_DISTRO" ]; then
    if [ -f /opt/ros/noetic/setup.bash ]; then
        echo "[1/6] Loading ROS Noetic..."
        source /opt/ros/noetic/setup.bash
    else
        echo "[ERROR] /opt/ros/noetic/setup.bash not found"
        exit 1
    fi
else
    echo "[1/6] ROS loaded: $ROS_DISTRO"
fi

# ---- 2. CRLF -> LF ----
echo "[2/6] Fixing line endings..."
find "$SRC_DIR" -type f \( -name "*.xml" -o -name "*.launch" -o -name "*.yaml" -o -name "*.py" -o -name "*.sh" \) -exec perl -i -pe 's/\r//g' {} \;
echo "  -> done"

# ---- 3. Livox ROS1 ----
LIVOX_DIR="$SRC_DIR/third_party/livox_ros_driver2"
if [ -d "$LIVOX_DIR" ]; then
    echo "[3/6] Configuring Livox ROS1..."
    cp "$LIVOX_DIR/package_ROS1.xml" "$LIVOX_DIR/package.xml"
    echo "  -> package_ROS1.xml copied to package.xml"
else
    echo "[3/6] Livox driver not found; skipping"
fi

# ---- 3.5. RoboSense manifest guard ----
RSLIDAR_DIR="$SRC_DIR/third_party/rslidar_sdk"
if [ -d "$RSLIDAR_DIR" ]; then
    if [ ! -s "$RSLIDAR_DIR/package.xml" ]; then
        echo "[3.5/6] Restoring RoboSense package.xml..."
        cat > "$RSLIDAR_DIR/package.xml" <<'EOF'
<?xml version="1.0"?>
<package format="3">
  <name>rslidar_sdk</name>
  <version>1.5.19</version>
  <description>The rslidar_sdk package</description>
  <maintainer email="amon.yang@robosense.cn">robosense</maintainer>
  <license>BSD</license>

  <buildtool_depend condition="$ROS_VERSION == 1">catkin</buildtool_depend>
  <buildtool_depend condition="$ROS_VERSION == 2">ament_cmake</buildtool_depend>

  <depend>libpcap</depend>
  <depend condition="$ROS_VERSION == 1">pcl_ros</depend>
  <depend condition="$ROS_VERSION == 2">rclcpp</depend>
  <depend condition="$ROS_VERSION == 1">roscpp</depend>
  <depend condition="$ROS_VERSION == 1">roslib</depend>
  <depend condition="$ROS_VERSION == 2">rslidar_msg</depend>
  <depend>sensor_msgs</depend>
  <depend>std_msgs</depend>
  <depend>yaml-cpp</depend>

  <export>
     <build_type condition="$ROS_VERSION == 2">ament_cmake</build_type>
  </export>
</package>
EOF
        echo "  -> rslidar_sdk/package.xml restored"
    else
        echo "[3.5/6] RoboSense package.xml OK"
    fi
else
    echo "[3.5/6] RoboSense driver not found; skipping"
fi

# ---- 4. ZED package layout ----
ZED_DIR="$SRC_DIR/third_party/zed-ros-wrapper"
if [ -d "$ZED_DIR" ]; then
    echo "[4/6] Cleaning stale ZED symlinks..."
    cd "$SRC_DIR"
    for old in zed_wrapper zed_nodelets zed_ros zed_interfaces zed-ros-interfaces; do
        [ -L "$old" ] && rm "$old"
    done
    echo "  -> use packages under third_party/zed-ros-wrapper directly"
else
    echo "[4/6] ZED driver not found; skipping"
fi

# ---- 5. catkin_make ----
echo "[5/6] Building..."
cd "$WS_DIR"
catkin_make -DCMAKE_BUILD_TYPE=Release -DROS_EDITION=ROS1

# ---- 6. source + verify ----
echo "[6/6] Verifying packages..."
source "$WS_DIR/devel/setup.bash"

ok() {
    rospack find "$1" >/dev/null 2>&1 && echo "  $1 OK" || echo "  $1 NOT FOUND"
}

echo ""
echo "Radars:"
ok livox_ros_driver2
ok rslidar_sdk
ok b2_sensors

echo ""
echo "ZED:"
ok zed_wrapper
ok zed_interfaces

echo ""
echo "=== done ==="
echo "source $WS_DIR/devel/setup.bash"

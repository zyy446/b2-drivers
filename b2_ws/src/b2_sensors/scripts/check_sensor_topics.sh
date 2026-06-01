#!/usr/bin/env bash
set -euo pipefail

if [ "$#" -lt 1 ]; then
  echo "Usage: $0 <pointcloud_topic> [imu_topic]"
  echo "Example: $0 /livox/lidar /livox/imu"
  echo "Example: $0 /b2/sensors/airy/points"
  exit 2
fi

POINT_TOPIC="$1"
IMU_TOPIC="${2:-}"

echo "== rostopic list =="
rostopic list

echo
echo "== point cloud header: ${POINT_TOPIC} =="
rostopic echo -n 1 "${POINT_TOPIC}/header"

echo
echo "== point cloud frequency: ${POINT_TOPIC} =="
rostopic hz "${POINT_TOPIC}"

if [ -n "${IMU_TOPIC}" ]; then
  echo
  echo "== imu header: ${IMU_TOPIC} =="
  rostopic echo -n 1 "${IMU_TOPIC}/header"

  echo
  echo "== imu frequency: ${IMU_TOPIC} =="
  rostopic hz "${IMU_TOPIC}"
fi


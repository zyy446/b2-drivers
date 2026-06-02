cmake_minimum_required(VERSION 3.0.2)
project(b2_sensors)

find_package(catkin REQUIRED COMPONENTS
  rospy
  sensor_msgs
  std_msgs
)

catkin_package()

install(DIRECTORY launch config docs scripts rviz
  DESTINATION ${CATKIN_PACKAGE_SHARE_DESTINATION}
  USE_SOURCE_PERMISSIONS
)

catkin_install_python(PROGRAMS
  scripts/radar_topic_check.py
  scripts/zed_topic_check.py
  DESTINATION ${CATKIN_PACKAGE_BIN_DESTINATION}
)

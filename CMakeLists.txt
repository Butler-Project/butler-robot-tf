cmake_minimum_required(VERSION 3.8)
project(robot_tf_publisher)

if(CMAKE_COMPILER_IS_GNUCXX OR CMAKE_CXX_COMPILER_ID MATCHES "Clang")
  add_compile_options(-Wall -Wextra -Wpedantic)
endif()

find_package(ament_cmake REQUIRED)

install(
  DIRECTORY launch urdf
  DESTINATION share/${PROJECT_NAME}
)

install(PROGRAMS
  scripts/dummy_joint_publisher.py
  DESTINATION lib/${PROJECT_NAME}
  RENAME dummy_joint_publisher
)

ament_package()

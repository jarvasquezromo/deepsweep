cmake_minimum_required(VERSION 3.22)
project(deepsweep_sim)

find_package(ament_cmake REQUIRED)

install(
  DIRECTORY config data launch scenarios
  DESTINATION share/${PROJECT_NAME}
)

if(BUILD_TESTING)
  find_package(ament_lint_auto REQUIRED)
  set(ament_cmake_copyright_FOUND TRUE)
  ament_lint_auto_find_test_dependencies()

  find_package(launch_testing_ament_cmake REQUIRED)
  add_launch_test(test/test_girona500_headless.py)
endif()

ament_package()

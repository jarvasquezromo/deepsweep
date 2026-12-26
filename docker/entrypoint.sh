#!/bin/bash

source "/opt/ros/${ROS_DISTRO}/setup.bash"
source "${UNDERLAY_WS}/install/setup.bash"
if [ -f "${WS}/install/setup.bash" ]; then
  source "${WS}/install/setup.bash"
fi

if [ "${BASH_SOURCE[0]}" = "$0" ]; then
  exec "$@"
fi

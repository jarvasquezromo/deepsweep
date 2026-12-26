#!/bin/bash
# Sources ROS, the Stonefish underlay and (if built) the project workspace.
# Used both as the container entrypoint and from ~/.bashrc.

source "/opt/ros/${ROS_DISTRO}/setup.bash"
source "${UNDERLAY_WS}/install/setup.bash"
if [ -f "${WS}/install/setup.bash" ]; then
  source "${WS}/install/setup.bash"
fi

# When sourced from .bashrc, stop here; when run as entrypoint, run the command.
if [ "${BASH_SOURCE[0]}" = "$0" ]; then
  exec "$@"
fi

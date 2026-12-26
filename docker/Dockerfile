# DeepSweep development image: ROS 2 + Stonefish + stonefish_ros2.
#
# Default distro is Jazzy (Ubuntu 24.04), because stonefish_ros2 does not build on Lyrical yet:
# it uses ament_target_dependencies and rclcpp::get_logging_directory, which Lyrical removed.
ARG ROS_DISTRO=jazzy
FROM ros:${ROS_DISTRO}-ros-base

ARG ROS_DISTRO
# Optional git refs (tag, branch or commit) to pin Stonefish versions; empty = default branch.
ARG STONEFISH_REF=
ARG STONEFISH_ROS2_REF=
ARG USERNAME=dev
ARG USER_UID=1000
ARG USER_GID=1000

ENV DEBIAN_FRONTEND=noninteractive \
    ROS_DISTRO=${ROS_DISTRO} \
    UNDERLAY_WS=/opt/underlay_ws \
    WS=/ws

# Build tools, Stonefish dependencies and OpenGL/X11 client libraries.
# The NVIDIA driver itself comes from the host at run time (NVIDIA Container Toolkit).
RUN apt-get update && apt-get install -y --no-install-recommends \
      build-essential cmake git sudo \
      ros-dev-tools \
      libglm-dev libsdl2-dev libfreetype6-dev \
      libgl1 libglx-mesa0 libegl1 mesa-utils \
      clang-format clang-tidy \
    && rm -rf /var/lib/apt/lists/*

# Stonefish (C++ library, installed to /usr/local).
# Stonefish 1.6 uses std::find_if without including <algorithm>, which newer GCC versions
# (such as the one in Ubuntu 26.04) reject, so the header is added from the command line.
RUN git clone https://github.com/patrykcieslak/stonefish.git /tmp/stonefish \
    && if [ -n "${STONEFISH_REF}" ]; then git -C /tmp/stonefish checkout "${STONEFISH_REF}"; fi \
    && cmake -S /tmp/stonefish -B /tmp/stonefish/build -DCMAKE_BUILD_TYPE=Release \
         -DCMAKE_CXX_FLAGS="-include algorithm" \
    && cmake --build /tmp/stonefish/build -j"$(nproc)" \
    && cmake --install /tmp/stonefish/build \
    && ldconfig \
    && rm -rf /tmp/stonefish

# stonefish_ros2 in an underlay workspace, so the project workspace only holds our code.
# Its package.xml asks for "pcl", which is not a rosdep key; pcl_conversions brings PCL in.
RUN mkdir -p ${UNDERLAY_WS}/src \
    && git clone https://github.com/patrykcieslak/stonefish_ros2.git ${UNDERLAY_WS}/src/stonefish_ros2 \
    && if [ -n "${STONEFISH_ROS2_REF}" ]; then git -C ${UNDERLAY_WS}/src/stonefish_ros2 checkout "${STONEFISH_ROS2_REF}"; fi \
    && apt-get update \
    && (rosdep init 2>/dev/null || true) && rosdep update --rosdistro ${ROS_DISTRO} \
    && rosdep install --from-paths ${UNDERLAY_WS}/src --ignore-src -y --skip-keys pcl --rosdistro ${ROS_DISTRO} \
    && rm -rf /var/lib/apt/lists/* \
    && . /opt/ros/${ROS_DISTRO}/setup.sh \
    && cd ${UNDERLAY_WS} && colcon build --cmake-args -DCMAKE_BUILD_TYPE=Release

# Non-root user with the host's UID/GID, so files written to the mounted repo stay yours.
# Recent ROS images ship an "ubuntu" user with UID 1000; remove it first.
# The build, install and log folders must exist here: new Docker volumes copy their owner
# from the image, and would otherwise belong to root.
RUN (userdel -r ubuntu 2>/dev/null || true) \
    && (getent group ${USER_GID} >/dev/null || groupadd --gid ${USER_GID} ${USERNAME}) \
    && useradd --uid ${USER_UID} --gid ${USER_GID} --create-home --shell /bin/bash ${USERNAME} \
    && echo "${USERNAME} ALL=(root) NOPASSWD:ALL" > /etc/sudoers.d/${USERNAME} \
    && mkdir -p ${WS}/src ${WS}/build ${WS}/install ${WS}/log \
    && chown -R ${USER_UID}:${USER_GID} ${WS}

COPY docker/entrypoint.sh /entrypoint.sh
RUN chmod +x /entrypoint.sh

USER ${USERNAME}
WORKDIR ${WS}
RUN rosdep update --rosdistro ${ROS_DISTRO} \
    && echo "source /entrypoint.sh" >> ~/.bashrc

ENTRYPOINT ["/entrypoint.sh"]
CMD ["bash"]

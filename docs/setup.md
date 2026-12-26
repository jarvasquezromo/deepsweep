# Setup

Everything runs in Docker, on any Linux host. Steps 1–3 work without a GPU.

## 1. Install Docker

Follow the official [Docker Engine installation guide](https://docs.docker.com/engine/install/), then the [post-installation steps](https://docs.docker.com/engine/install/linux-postinstall/) to run it without `sudo`.

## 2. Get the code

```bash
git clone https://github.com/jarvasquezromo/deepsweep.git
cd deepsweep/docker
```

Create `docker/.env` with your user's IDs, so files written by the container stay yours, and a data folder. The data folder is mounted at `/data` in the container and holds datasets, bags, videos and weights:

```bash
DATA_DIR="$HOME/deepsweep-data"   # any folder with enough space
mkdir -p "$DATA_DIR"
printf "UID=%s\nGID=%s\nDATA_DIR=%s\n" "$(id -u)" "$(id -g)" "$DATA_DIR" > .env
```

## 3. Build (headless)

Run every `docker compose` command from the `docker/` folder.

```bash
docker compose build                 # slow the first time: Stonefish compiles here
docker compose run --rm dev
# inside the container:
colcon build --symlink-install
```

The image uses ROS 2 Jazzy, because `stonefish_ros2` does not build on Lyrical yet. To try another distro, set `ROS_DISTRO` in `docker/.env`, run `docker compose down -v` to clear the build volumes, and build again.

## 4. Graphics (NVIDIA GPU)

Install the NVIDIA driver on the host, then the [NVIDIA Container Toolkit](https://docs.nvidia.com/datacenter/cloud-native/container-toolkit/latest/install-guide.html), including its Docker configuration step.

From a desktop session on the machine, not plain SSH:

```bash
xhost +local:docker
docker compose run --rm sim
# inside the container:
glxinfo -B | grep "OpenGL version"   # needs 4.3 or higher
```

## 5. Code style checks

Install [pre-commit](https://pre-commit.com/#install) on the host, then run this once in the repository root:

```bash
pre-commit install
```

It downloads the formatters it needs and checks the changed files before each commit. To check everything, run `pre-commit run --all-files`.

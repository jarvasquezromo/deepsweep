# DeepSweep

ROS 2 + Stonefish simulation of an underwater robot that detects, grasps and stores marine litter, and returns to a dock to empty its basket.

> Status: setting up the environment (stage 1 of 8).

## What it does

1. **Searches** the seabed in a lawnmower pattern.
2. **Detects** litter (bottles, bags, cans) with a camera-based detector.
3. **Grasps** each item with a manipulator arm and drops it into an onboard basket.
4. When the basket is full, **navigates back** to a dock, docks using visual markers, empties the basket, and resumes the search.

Along the way it deals with what makes underwater manipulation hard: no GPS below the surface, poor visibility, currents, and a vehicle whose weight and buoyancy change as the basket fills.

## Stack

| Part | Choice |
| --- | --- |
| Environment | Docker (Ubuntu 24.04 image on any Linux host) |
| Middleware | ROS 2 Jazzy (Lyrical once `stonefish_ros2` supports it) |
| Simulator | [Stonefish](https://github.com/patrykcieslak/stonefish) + [stonefish_ros2](https://github.com/patrykcieslak/stonefish_ros2) |
| Vehicle | Girona 500 with arm (first), then a custom design |
| Detection | YOLO, trained on simulated images + the TrashCan dataset |
| Manipulation | MoveIt 2 |
| Localization | EKF fusing DVL, IMU and depth |
| Mission logic | Behavior tree |

## Repository layout

```
deepsweep/
├── docker/                  # Dockerfile, entrypoint and Compose services
├── docs/                    # setup guide
├── deepsweep_description/   # robot model, meshes, basket      (stage 2)
├── deepsweep_sim/           # Stonefish scenarios and launch    (stage 1–2)
├── deepsweep_perception/    # litter detector                   (stage 3)
├── deepsweep_manipulation/  # grasp and stow                    (stage 4)
├── deepsweep_navigation/    # localization and coverage         (stage 5)
└── deepsweep_mission/       # behavior tree, docking            (stage 6)
```

Packages are created as each stage starts; not all of them exist yet.

## Getting started

Everything runs in Docker. Follow the [setup guide](docs/setup.md).

## Code style

C++ follows the ROS 2 style (Google-based, 100 columns), formatted with `clang-format`. Python follows PEP 8 (99 columns, single quotes), linted and formatted with `ruff`.

`pre-commit` runs both on the changed files before each commit, plus basic file checks (whitespace, YAML and XML syntax, merge conflict markers, files over 1 MB). [Install it once](docs/setup.md#5-code-style-checks), then check the whole repository with `pre-commit run --all-files`.

`clang-tidy` is configured in `.clang-tidy` for static analysis of C++. It is not part of `pre-commit`; run it in the `dev` container on the files you change.

## License

[Apache-2.0](LICENSE), except the Stonefish scenarios and meshes in `deepsweep_sim`, which are under [GPL-3.0-or-later](deepsweep_sim/LICENSES/GPL-3.0.txt).

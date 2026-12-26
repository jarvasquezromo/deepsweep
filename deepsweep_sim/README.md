# deepsweep_sim

Stonefish scenarios and launch files. For now it holds one: the Girona 500 AUV above a flat seabed.

## Launch

In the `dev` container, after `colcon build --symlink-install` and `source install/setup.bash`:

```bash
ros2 launch deepsweep_sim girona500.launch.py headless:=true
```

Leave out `headless:=true` to open the Stonefish window. That needs the `sim` container and a GPU with OpenGL 4.3 or higher.

| Launch argument | Default | Meaning |
| --- | --- | --- |
| `headless` | `false` | Run without graphics or a GPU |
| `params_file` | `config/girona500.yaml` | Parameters used by the scenario |
| `simulation_rate` | `100.0` | Physics steps per second |
| `window_res_x`, `window_res_y` | `800`, `600` | Window size in pixels |
| `rendering_quality` | `medium` | `low`, `medium` or `high` |

## Parameters

Set in `config/girona500.yaml` and read once, when the scenario loads. The vectors are strings because `stonefish_ros2` only substitutes string parameters.

| Parameter | Default | Meaning |
| --- | --- | --- |
| `robot_name` | `girona500` | Robot name and topic prefix |
| `robot_position` | `"0.0 0.0 2.0"` | Start position in `world_ned`, in metres |
| `current_velocity` | `"0.0 0.0 0.0"` | Uniform water current in `world_ned`, in m/s |

## Topics

Stonefish uses north-east-down (NED) axes, so `z` is depth and grows downwards. These topics are not converted to the ROS convention.

| Topic | Type | Direction |
| --- | --- | --- |
| `/girona500/odometry` | `nav_msgs/msg/Odometry` | out |
| `/girona500/imu` | `sensor_msgs/msg/Imu` | out |
| `/girona500/dvl` | `stonefish_ros2/msg/DVL` | out |
| `/girona500/altitude` | `sensor_msgs/msg/Range` | out |
| `/girona500/pressure` | `sensor_msgs/msg/FluidPressure` | out |
| `/girona500/gps` | `sensor_msgs/msg/NavSatFix` | out |
| `/girona500/thruster_state` | `stonefish_ros2/msg/ThrusterState` | out |
| `/girona500/thruster_setpoints` | `std_msgs/msg/Float64MultiArray` | in |

`thruster_setpoints` takes five values between -1 and 1, in this order: surge port, surge starboard, heave bow, heave stern, sway. Equal positive surge setpoints push the vehicle backwards.

## Tests

`colcon test --packages-select deepsweep_sim` runs the linters and a headless simulation, which checks that the scenario loads and that the vehicle, which is slightly buoyant, rises in still water.

## License

The code is under [Apache-2.0](../LICENSE). The files in `scenarios/` and `data/` come from [Stonefish](https://github.com/patrykcieslak/stonefish) (`Tests/Data`, commit `e296941`) and stay under [GPL-3.0-or-later](LICENSES/GPL-3.0.txt). The scenarios are modified; the meshes and texture are not.

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.conditions import IfCondition, UnlessCondition
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare


def generate_launch_description() -> LaunchDescription:
    share = FindPackageShare('deepsweep_sim')
    headless = LaunchConfiguration('headless')
    params_file = LaunchConfiguration('params_file')
    simulator_arguments = [
        PathJoinSubstitution([share, 'data']),
        PathJoinSubstitution([share, 'scenarios', 'girona500.scn']),
        LaunchConfiguration('simulation_rate'),
    ]
    window_arguments = [
        LaunchConfiguration('window_res_x'),
        LaunchConfiguration('window_res_y'),
        LaunchConfiguration('rendering_quality'),
    ]

    return LaunchDescription(
        [
            DeclareLaunchArgument(
                'headless',
                default_value='false',
                choices=['true', 'false'],
                description='Run without graphics or a GPU',
            ),
            DeclareLaunchArgument(
                'params_file',
                default_value=PathJoinSubstitution([share, 'config', 'girona500.yaml']),
                description='Parameters used by the scenario',
            ),
            DeclareLaunchArgument(
                'simulation_rate',
                default_value='100.0',
                description='Physics steps per second',
            ),
            DeclareLaunchArgument('window_res_x', default_value='800'),
            DeclareLaunchArgument('window_res_y', default_value='600'),
            DeclareLaunchArgument(
                'rendering_quality',
                default_value='medium',
                choices=['low', 'medium', 'high'],
            ),
            Node(
                package='stonefish_ros2',
                executable='stonefish_simulator_nogpu',
                name='stonefish_simulator',
                arguments=simulator_arguments,
                parameters=[params_file],
                output='screen',
                condition=IfCondition(headless),
            ),
            Node(
                package='stonefish_ros2',
                executable='stonefish_simulator',
                name='stonefish_simulator',
                arguments=simulator_arguments + window_arguments,
                parameters=[params_file],
                output='screen',
                condition=UnlessCondition(headless),
            ),
        ]
    )

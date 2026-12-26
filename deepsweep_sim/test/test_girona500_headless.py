import time
import unittest

from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import PathJoinSubstitution
from launch_ros.substitutions import FindPackageShare
from launch_testing.actions import ReadyToTest
from nav_msgs.msg import Odometry
import rclpy

ODOMETRY_TOPIC = '/girona500/odometry'
MESSAGE_COUNT = 30
TIMEOUT_S = 30.0


def generate_test_description():
    launch_file = PathJoinSubstitution(
        [FindPackageShare('deepsweep_sim'), 'launch', 'girona500.launch.py']
    )
    simulation = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(launch_file),
        launch_arguments={'headless': 'true'}.items(),
    )
    return LaunchDescription([simulation, ReadyToTest()])


class TestGirona500Headless(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        rclpy.init()
        cls.node = rclpy.create_node('test_girona500_headless')

    @classmethod
    def tearDownClass(cls):
        cls.node.destroy_node()
        rclpy.shutdown()

    def test_vehicle_floats_up_in_still_water(self, proc_output):
        messages = []
        self.node.create_subscription(Odometry, ODOMETRY_TOPIC, messages.append, 10)
        deadline = time.monotonic() + TIMEOUT_S
        while len(messages) < MESSAGE_COUNT and time.monotonic() < deadline:
            rclpy.spin_once(self.node, timeout_sec=0.1)

        self.assertGreaterEqual(len(messages), MESSAGE_COUNT)
        self.assertLess(
            messages[-1].pose.pose.position.z,
            messages[0].pose.pose.position.z,
        )
        output = ''.join(event.text.decode() for event in proc_output)
        self.assertNotIn('Parsing of scenario file', output)

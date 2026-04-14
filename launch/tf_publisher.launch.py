import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.conditions import IfCondition
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node

def generate_launch_description():
    pkg_share = get_package_share_directory('robot_tf_publisher')
    urdf_file = os.path.join(pkg_share, 'urdf', 'robot.urdf')

    with open(urdf_file, 'r') as infp:
        robot_desc = infp.read()

    return LaunchDescription([
        DeclareLaunchArgument(
            'use_dummy_joint_publisher',
            default_value='false',
            description='Launch dummy joint state publisher with static zero values'
        ),
        Node(
            package='robot_state_publisher',
            executable='robot_state_publisher',
            name='robot_state_publisher',
            output='screen',
            parameters=[{'robot_description': robot_desc}]
        ),
        Node(
            package='robot_tf_publisher',
            executable='dummy_joint_publisher',
            name='dummy_joint_publisher',
            output='screen',
            condition=IfCondition(LaunchConfiguration('use_dummy_joint_publisher'))
        ),
    ])

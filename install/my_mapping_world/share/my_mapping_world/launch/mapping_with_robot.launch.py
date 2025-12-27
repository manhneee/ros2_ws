from launch import LaunchDescription
from launch.actions import ExecuteProcess, IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node
from launch.substitutions import Command
from ament_index_python.packages import get_package_share_directory
import os


def generate_launch_description():

    # World
    world = os.path.join(
        get_package_share_directory('my_mapping_world'),
        'worlds',
        'mapping_world.sdf'
    )

    # TurtleBot3 spawn launch
    turtlebot3_spawn = os.path.join(
        get_package_share_directory('turtlebot3_gazebo'),
        'launch',
        'spawn_turtlebot3.launch.py'
    )

    # TurtleBot3 URDF
    urdf = os.path.join(
        get_package_share_directory('turtlebot3_description'),
        'urdf',
        'turtlebot3_burger.urdf.xacro'
    )

    return LaunchDescription([

        # 1️⃣ Gazebo
        ExecuteProcess(
            cmd=['gz', 'sim', '-s', world],
            output='screen'
        ),

        # 2️⃣ Spawn robot
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(turtlebot3_spawn)
        ),

        # 3️⃣ Robot State Publisher (CRITICAL)
        Node(
            package='robot_state_publisher',
            executable='robot_state_publisher',
            output='screen',
            parameters=[{
                'robot_description': Command(['xacro ', urdf]),
                'use_sim_time': True
            }]
        ),
    ])

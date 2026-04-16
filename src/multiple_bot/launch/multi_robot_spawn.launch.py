#!/usr/bin/env python3
#
# Copyright 2019 ROBOTIS CO., LTD.
# ... (license text) ...

import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription # <-- ADD THIS IMPORT
from launch.launch_description_sources import PythonLaunchDescriptionSource # <-- ADD THIS IMPORT
from launch.substitutions import LaunchConfiguration, Command
from launch_ros.actions import Node

def generate_launch_description():
    # --- 1. SETUP AND CONFIGURATION ---
    use_sim_time = LaunchConfiguration('use_sim_time', default='true')
    pkg_gazebo_ros = get_package_share_directory('gazebo_ros')
    
    world_file_name = 'turtlebot3_house.world'
    world = os.path.join(get_package_share_directory('turtlebot3_gazebo'), 'worlds', world_file_name)
    
    robot_desc_path = os.path.join(get_package_share_directory("turtlebot3_description"), "urdf", "turtlebot3_burger.urdf")

    # --- 2. DEFINE ROBOT NAMES AND POSITIONS ---
    robot1_name = "robot1"
    robot1_x_pos = '0.0'
    robot1_y_pos = '-0.5'

    robot2_name = "robot2"
    robot2_x_pos = '0.0'
    robot2_y_pos = '0.5'
    
    # --- 3. ASSEMBLE THE LAUNCH DESCRIPTION ---
    return LaunchDescription([
        # --- THIS IS THE CORRECTED PART TO START GAZEBO ---
        # This starts the Gazebo server (physics engine)
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(
                os.path.join(pkg_gazebo_ros, 'launch', 'gzserver.launch.py')
            ),
            launch_arguments={'world': world}.items()
        ),
        # This starts the Gazebo client (the GUI window)
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(
                os.path.join(pkg_gazebo_ros, 'launch', 'gzclient.launch.py')
            )
        ),
        
        # --- The rest of your code is perfect and does not need to change ---
        # --- PREPARE ROBOT 1'S BLUEPRINT ---
        Node(
            package='robot_state_publisher',
            # ... (rest of robot_state_publisher for robot1) ...
            executable='robot_state_publisher',
            name='robot_state_publisher',
            namespace=robot1_name,
            parameters=[{'frame_prefix': robot1_name + '/', 'use_sim_time': use_sim_time, 'robot_description': Command(['xacro ', robot_desc_path, ' robot_name:=', robot1_name])}],
            output="screen"
        ),

        # --- PREPARE ROBOT 2'S BLUEPRINT ---
        Node(
            package='robot_state_publisher',
            # ... (rest of robot_state_publisher for robot2) ...
            executable='robot_state_publisher',
            name='robot_state_publisher',
            namespace=robot2_name,
            parameters=[{'frame_prefix': robot2_name + '/', 'use_sim_time': use_sim_time, 'robot_description': Command(['xacro ', robot_desc_path, ' robot_name:=', robot2_name])}],
            output="screen"
        ),

        # --- SPAWN ROBOT 1 INTO GAZEBO ---
        Node(
            package='gazebo_ros',
            # ... (rest of spawner for robot1) ...
            executable='spawn_entity.py',
            arguments=[
                '-topic', f'/{robot1_name}/robot_description',
                '-entity', robot1_name,
                '-x', robot1_x_pos,
                '-y', robot1_y_pos,
                '-z', '0.01'
            ],
            output='screen'
        ),

        # --- SPAWN ROBOT 2 INTO GAZEBO ---
        Node(
            package='gazebo_ros',
            # ... (rest of spawner for robot2) ...
            executable='spawn_entity.py',
            arguments=[
                '-topic', f'/{robot2_name}/robot_description',
                '-entity', robot2_name,
                '-x', robot2_x_pos,
                '-y', robot2_y_pos,
                '-z', '0.01'
            ],
            output='screen'
        )
    ])
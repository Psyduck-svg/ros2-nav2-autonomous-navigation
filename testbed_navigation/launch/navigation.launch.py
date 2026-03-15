from launch import LaunchDescription
from launch_ros.actions import Node
import os

def generate_launch_description():

    params_file = os.path.join(
        os.getenv('HOME'),
        'assignment_ws',
        'src',
        'testbed_navigation',
        'config',
        'nav2_params.yaml'
    )

    planner = Node(
        package='nav2_planner',
        executable='planner_server',
        name='planner_server',
        output='screen',
        parameters=[params_file]
    )

    controller = Node(
        package='nav2_controller',
        executable='controller_server',
        name='controller_server',
        output='screen',
        parameters=[params_file]
    )

    bt = Node(
        package='nav2_bt_navigator',
        executable='bt_navigator',
        name='bt_navigator',
        output='screen',
        parameters=[params_file]
    )

    behavior = Node(
    	package='nav2_behaviors',
    	executable='behavior_server',
    	name='behavior_server',
    	output='screen',
    	parameters=[params_file]
    ),

    return LaunchDescription([
        planner,
        controller,
        bt
    ])

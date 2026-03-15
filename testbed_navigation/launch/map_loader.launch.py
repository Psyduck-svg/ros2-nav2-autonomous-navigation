from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():

    map_server = Node(
        package="nav2_map_server",
        executable="map_server",
        name="map_server",
        output="screen",
        parameters=[{
            "use_sim_time": True,
            "yaml_filename": "/root/assignment_ws/src/l1-Psyduck-svg/testbed_bringup/maps/testbed_world.yaml"
        }]
    )

    return LaunchDescription([
        map_server
    ])

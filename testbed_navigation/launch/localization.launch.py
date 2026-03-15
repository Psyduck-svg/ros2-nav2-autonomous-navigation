from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():

    amcl = Node(
        package="nav2_amcl",
        executable="amcl",
        name="amcl",
        output="screen",
        parameters=["/root/assignment_ws/src/testbed_navigation/config/amcl_params.yaml"]
    )

    return LaunchDescription([
        amcl
    ])

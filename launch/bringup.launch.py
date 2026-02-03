from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():

    tg30_scan_node = Node(
        package='tg30_lidar',
        executable='tg30_scan',
        name='tg30_scan',
        output='screen'
    )

    static_tf_lidar = Node(
        package='tf2_ros',
        executable='static_transform_publisher',
        name='base_to_laser_tf',
        arguments=['0', '0', '0', '0', '0', '0', 'base_link', 'laser_frame'],
        output='screen'
    )

    fake_odom_node = Node(
        package='tg30_lidar',
        executable='fake_odom',
        name='fake_odom',
        output='screen'
    )

    return LaunchDescription([
        tg30_scan_node,
        static_tf_lidar,
        fake_odom_node
    ])

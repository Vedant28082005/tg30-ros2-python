import rclpy
from rclpy.node import Node
from geometry_msgs.msg import TransformStamped
from tf2_ros import TransformBroadcaster
import math
import time


class FakeOdom(Node):
    def __init__(self):
        super().__init__('fake_odom')

        self.br = TransformBroadcaster(self)
        self.timer = self.create_timer(0.1, self.publish_odom)

        self.x = 0.0
        self.y = 0.0
        self.yaw = 0.0
        self.v = 0.02       # meters per second
        self.w = 0.05       # rad/sec

        self.last_time = time.time()

    def publish_odom(self):
        now = time.time()
        dt = now - self.last_time
        self.last_time = now

        # Update fake pose
        self.x += self.v * math.cos(self.yaw) * dt
        self.y += self.v * math.sin(self.yaw) * dt
        self.yaw += self.w * dt

        t = TransformStamped()
        t.header.stamp = self.get_clock().now().to_msg()
        t.header.frame_id = 'odom'
        t.child_frame_id = 'base_link'

        t.transform.translation.x = self.x
        t.transform.translation.y = self.y
        t.transform.translation.z = 0.0

        t.transform.rotation.z = math.sin(self.yaw / 2.0)
        t.transform.rotation.w = math.cos(self.yaw / 2.0)

        self.br.sendTransform(t)


def main():
    rclpy.init()
    node = FakeOdom()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()

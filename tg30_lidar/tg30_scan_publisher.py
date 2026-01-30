import rclpy
from rclpy.node import Node
from sensor_msgs.msg import LaserScan
import ydlidar
import math
import time


class TG30Publisher(Node):

    def __init__(self):
        super().__init__('tg30_lidar_node')

        self.publisher = self.create_publisher(LaserScan, '/scan', 10)

        # ---- YDLIDAR SETUP ----
        self.lidar = ydlidar.CYdLidar()
        self.lidar.setlidaropt(ydlidar.LidarPropSerialPort, "/dev/ttyUSB0")
        self.lidar.setlidaropt(ydlidar.LidarPropSerialBaudrate, 512000)
        self.lidar.setlidaropt(ydlidar.LidarPropLidarType, ydlidar.TYPE_TRIANGLE)
        self.lidar.setlidaropt(ydlidar.LidarPropDeviceType, ydlidar.YDLIDAR_TYPE_SERIAL)
        self.lidar.setlidaropt(ydlidar.LidarPropScanFrequency, 10.0)
        self.lidar.setlidaropt(ydlidar.LidarPropSampleRate, 20)
        self.lidar.setlidaropt(ydlidar.LidarPropSingleChannel, False)

        if not self.lidar.initialize() or not self.lidar.turnOn():
            self.get_logger().error("Failed to start TG30")
            exit(1)

        self.scan = ydlidar.LaserScan()

        self.timer = self.create_timer(0.1, self.publish_scan)  # 10 Hz

    def publish_scan(self):
        if not self.lidar.doProcessSimple(self.scan):
            return

        msg = LaserScan()
        msg.header.stamp = self.get_clock().now().to_msg()
        msg.header.frame_id = "laser_frame"

        msg.angle_min = self.scan.config.min_angle
        msg.angle_max = self.scan.config.max_angle
        msg.angle_increment = self.scan.config.angle_increment
        msg.scan_time = self.scan.config.scan_time
        msg.range_min = 0.05
        msg.range_max = 30.0

        msg.ranges = [p.range for p in self.scan.points]
        msg.intensities = [float(p.intensity) for p in self.scan.points]

        self.publisher.publish(msg)


def main():
    rclpy.init()
    node = TG30Publisher()
    rclpy.spin(node)

    node.lidar.turnOff()
    node.lidar.disconnecting()
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()


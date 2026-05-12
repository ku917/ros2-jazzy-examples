# sensor_fusion.py
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import LaserScan
from nav_msgs.msg import Odometry

class SensorFusionNode(Node):
    def __init__(self):
        super().__init__('sensor_fusion_node')
        self.latest_scan = None
        self.latest_odom = None

        self.create_subscription(LaserScan, '/scan', self.scan_callback, 10)
        self.create_subscription(Odometry, '/odom', self.odom_callback, 10)
        self.create_timer(1.0, self.fuse_data)

    def scan_callback(self, msg):
        self.latest_scan = msg

    def odom_callback(self, msg):
        self.latest_odom = msg

    def fuse_data(self):
        if self.latest_scan is None or self.latest_odom is None:
            self.get_logger().warn('Waiting for both topics...')
            return
        min_range = min(r for r in self.latest_scan.ranges if r > 0.1)
        x = self.latest_odom.pose.pose.position.x
        y = self.latest_odom.pose.pose.position.y
        self.get_logger().info(
            f'Robot at ({x:.2f}, {y:.2f}) | Closest obstacle: {min_range:.2f} m')

def main(args=None):
    rclpy.init(args=args)
    node = SensorFusionNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()

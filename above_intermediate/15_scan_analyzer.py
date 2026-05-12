# scan_analyzer.py
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import LaserScan
from std_msgs.msg import Float32MultiArray
import statistics

class ScanAnalyzer(Node):
    def __init__(self):
        super().__init__('scan_analyzer')
        self.create_subscription(LaserScan, '/scan', self.scan_callback, 10)
        self.stats_pub = self.create_publisher(Float32MultiArray, '/scan_stats', 10)

    def scan_callback(self, msg):
        valid = [r for r in msg.ranges
                 if msg.range_min < r < msg.range_max]
        if not valid:
            self.get_logger().warn('No valid scan data.')
            return

        mean   = statistics.mean(valid)
        median = statistics.median(valid)
        stdev  = statistics.stdev(valid) if len(valid) > 1 else 0.0
        min_r  = min(valid)
        max_r  = max(valid)

        self.get_logger().info(
            f'Ranges → Min: {min_r:.2f} | Max: {max_r:.2f} | '
            f'Mean: {mean:.2f} | Median: {median:.2f} | StdDev: {stdev:.2f}')

        stats_msg = Float32MultiArray()
        stats_msg.data = [mean, median, stdev, min_r, max_r]
        self.stats_pub.publish(stats_msg)

def main(args=None):
    rclpy.init(args=args)
    node = ScanAnalyzer()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()

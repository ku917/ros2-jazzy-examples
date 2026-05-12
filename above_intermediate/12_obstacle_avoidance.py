# obstacle_avoidance.py
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import LaserScan
from geometry_msgs.msg import Twist

SAFE_DISTANCE = 0.5   # meters

class ObstacleAvoider(Node):
    def __init__(self):
        super().__init__('obstacle_avoider')
        self.cmd_pub = self.create_publisher(Twist, '/cmd_vel', 10)
        self.create_subscription(LaserScan, '/scan', self.scan_callback, 10)

    def scan_callback(self, msg):
        # Check the front 30° cone (indices around the center)
        n = len(msg.ranges)
        front = msg.ranges[n // 2 - 15 : n // 2 + 15]
        front_clear = [r for r in front if r > 0.1]
        min_front = min(front_clear) if front_clear else float('inf')

        twist = Twist()
        if min_front < SAFE_DISTANCE:
            twist.linear.x = 0.0
            twist.angular.z = 0.5   # turn in place
            self.get_logger().warn(f'Obstacle at {min_front:.2f} m — turning!')
        else:
            twist.linear.x = 0.2
            twist.angular.z = 0.0
            self.get_logger().info(f'Path clear ({min_front:.2f} m) — moving forward.')
        self.cmd_pub.publish(twist)

def main(args=None):
    rclpy.init(args=args)
    node = ObstacleAvoider()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()

# cmd_vel_publisher.py
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist

class CmdVelPublisher(Node):
    def __init__(self):
        super().__init__('cmd_vel_publisher')
        self.publisher_ = self.create_publisher(Twist, '/cmd_vel', 10)
        self.timer = self.create_timer(0.1, self.move_forward)
        self.duration = 0
        self.get_logger().info('Moving forward...')

    def move_forward(self):
        msg = Twist()
        msg.linear.x = 0.2   # m/s forward
        msg.angular.z = 0.0
        self.publisher_.publish(msg)
        self.duration += 1
        if self.duration >= 30:   # stop after 3 seconds
            msg.linear.x = 0.0
            self.publisher_.publish(msg)
            self.get_logger().info('Stopped.')
            raise SystemExit

def main(args=None):
    rclpy.init(args=args)
    node = CmdVelPublisher()
    try:
        rclpy.spin(node)
    except SystemExit:
        pass
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()

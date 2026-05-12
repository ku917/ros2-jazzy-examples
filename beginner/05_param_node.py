# param_node.py
import rclpy
from rclpy.node import Node

class ParamNode(Node):
    def __init__(self):
        super().__init__('param_node')
        self.declare_parameter('robot_name', 'Jazzy Bot')
        name = self.get_parameter('robot_name').get_parameter_value().string_value
        self.get_logger().info(f'Robot name is: {name}')

def main(args=None):
    rclpy.init(args=args)
    node = ParamNode()
    rclpy.spin_once(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()

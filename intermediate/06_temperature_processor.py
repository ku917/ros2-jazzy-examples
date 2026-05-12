# temperature_processor.py
import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32

class TemperatureProcessor(Node):
    def __init__(self):
        super().__init__('temperature_processor')
        self.subscription = self.create_subscription(
            Float32, 'temperature', self.callback, 10)
        self.readings = []

    def callback(self, msg):
        self.readings.append(msg.data)
        avg = sum(self.readings) / len(self.readings)
        self.get_logger().info(
            f'Latest: {msg.data:.2f}°C | Running Avg: {avg:.2f}°C')

def main(args=None):
    rclpy.init(args=args)
    node = TemperatureProcessor()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()

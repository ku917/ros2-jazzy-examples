# lifecycle_node_example.py
import rclpy
from rclpy.lifecycle import LifecycleNode, TransitionCallbackReturn
from std_msgs.msg import String

class ManagedPublisher(LifecycleNode):
    def __init__(self):
        super().__init__('managed_publisher')
        self._pub = None

    def on_configure(self, state):
        self.get_logger().info('Configuring...')
        self._pub = self.create_lifecycle_publisher(String, 'lifecycle_topic', 10)
        self._timer = self.create_timer(1.0, self.publish_msg)
        return TransitionCallbackReturn.SUCCESS

    def on_activate(self, state):
        self.get_logger().info('Activating...')
        return super().on_activate(state)

    def on_deactivate(self, state):
        self.get_logger().info('Deactivating...')
        return super().on_deactivate(state)

    def on_cleanup(self, state):
        self.destroy_timer(self._timer)
        self.destroy_publisher(self._pub)
        return TransitionCallbackReturn.SUCCESS

    def publish_msg(self):
        if self._pub and self._pub.is_activated:
            msg = String()
            msg.data = 'Lifecycle message'
            self._pub.publish(msg)

def main(args=None):
    rclpy.init(args=args)
    node = ManagedPublisher()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()

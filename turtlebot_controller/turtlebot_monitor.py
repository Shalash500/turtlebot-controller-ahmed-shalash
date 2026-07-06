import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist

class TurtlebotMonitor(Node):
    def __init__(self):
        super().__init__("turtlebot_monitor")
        
        # Create a subscriber to the '/cmd_vel' topic, listening for Twist messages
        self.subscription = self.create_subscription(
            Twist, "/cmd_vel", self.listener_callback, 10
        )
        self.get_logger().info("Monitor Node has started. Waiting for commands...")

    def listener_callback(self, msg):
        # Extract linear.x value (forward/backward speed) from the incoming message
        linear_x = msg.linear.x
        
        # Extract angular.z value (turning speed) from the incoming message
        angular_z = msg.angular.z
        
        self.get_logger().info(f"Robot Command Received -> Linear: {linear_x:.2f}, Angular: {angular_z:.2f}")

def main(args=None):
    rclpy.init(args=args)
    node = TurtlebotMonitor()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == "__main__":
    main()
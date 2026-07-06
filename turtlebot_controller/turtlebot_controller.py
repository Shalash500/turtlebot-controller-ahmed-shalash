import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
import sys, termios, tty # Import libraries to read raw keyboard inputs from the terminal

# Setting the movement speed
linear_speed = 0.1
angular_speed = 0.5

# Dictionary linking keys to (linear.x, angular.z) movement values
KEY_BINDINGS = {
    'w': (linear_speed, 0.0),   # Move forward
    's': (-linear_speed, 0.0),  # Move backward
    'a': (0.0, angular_speed),   # Turn left
    'd': (0.0, -angular_speed)   # Turn right
}

def get_key(settings):
    # Function to read a single keypress from the terminal without pressing Enter
    tty.setraw(sys.stdin.fileno()) # Set terminal to raw mode
    key = sys.stdin.read(1) # Read exactly 1 character
    termios.tcsetattr(sys.stdin, termios.TCSADRAIN, settings) # Restore terminal settings
    return key

class TurtlebotController(Node):
    def __init__(self):
        super().__init__("turtlebot_controller")
        # Create a publisher that publishes on /cmd_vel topic
        self.publisher_ = self.create_publisher(Twist, "/cmd_vel", 10)
        self.get_logger().info("TurtleBot Controller Started. Use W/A/S/D to move, Q to quit.")

    def run_teleop(self):
        # Save standard terminal settings to restore them later
        settings = termios.tcgetattr(sys.stdin)
        msg = Twist() # Create an empty Twist message

        try:
            while True: # Loop continuously to read keys
                key = get_key(settings) # Capture keyboard input

                if key in KEY_BINDINGS:
                    # If valid key, set linear.x and angular.z from dictionary
                    msg.linear.x = KEY_BINDINGS[key][0]
                    msg.angular.z = KEY_BINDINGS[key][1]
                    self.publisher_.publish(msg) # Publish the movement command
                elif key == 'q':
                    # Stop the robot and exit when 'Q' is pressed
                    msg.linear.x = 0.0
                    msg.angular.z = 0.0
                    self.publisher_.publish(msg) # Publish zero velocity to stop
                    self.get_logger().info('Exiting controller...')
                    break # Break the loop to stop the node
                else:
                    # If an invalid key is pressed, stop moving
                    msg.linear.x = 0.0
                    msg.angular.z = 0.0
                    self.publisher_.publish(msg)

        except Exception as e:
            self.get_logger().error(f'Error: {e}')
        finally:
            # Ensure the terminal is returned to normal mode when exiting
            termios.tcsetattr(sys.stdin, termios.TCSADRAIN, settings)

def main(args=None):
    rclpy.init(args=args)
    node = TurtlebotController()
    node.run_teleop()
    node.destroy_node()
    rclpy.shutdown()

if __name__ == "__main__":
    main()
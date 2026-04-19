import rclpy
from rclpy.node import Node
from sensor_msgs.msg import LaserScan
from geometry_msgs.msg import Twist

class MazeSolver(Node):

    def __init__(self):
        super().__init__('maze_solver')
        self.sub = self.create_subscription(LaserScan, '/scan', self.scan_callback, 10)
        self.pub = self.create_publisher(Twist, '/cmd_vel', 10)

    def scan_callback(self, msg):
        ranges = msg.ranges
        # استخدم Right-hand rule
        front = min(min(ranges[0:10]), min(ranges[-10:]))
        right = min(ranges[260:280])
        left = min(ranges[80:100])

        twist = Twist()
        if right > 0.5:
            twist.angular.z = -0.5
        elif front > 0.5:
            twist.linear.x = 0.2
        else:
            twist.angular.z = 0.5

        self.pub.publish(twist)

def main(args=None):
    rclpy.init(args=args)
    node = MazeSolver()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()

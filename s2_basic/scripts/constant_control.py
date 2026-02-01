#! /usr/bin/env python3

import rclpy
from rclpy.node import Node 

from geometry_msgs.msg import Twist

class ConstantControl(Node):
    def __init__(self) -> None:
        super().__init__('constant_control')

        self.cmd_vel_pub = self.create_publisher(Twist, "/cmd_vel", 10)
        
        self.timer = self.create_timer(0.2, self.timer_callback)

        self.get_logger().info('ConstantControl node has started.')

    def timer_callback(self) -> None:
        #self.get_logger().info('sending constant control...')
        msg = Twist()
        msg.linear.x = 0.2
        msg.angular.z = 0.0

        self.cmd_vel_pub.publish(msg)
        self.get_logger().info('Pbulishing constant /cmd_vel')


def main(args = None) -> None:
    rclpy.init(args = args)

    node = ConstantControl()

    rclpy.spin(node)

    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
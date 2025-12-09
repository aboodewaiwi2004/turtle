#!/usr/bin/env python3
import sys
import math
import rclpy
from rclpy.node import Node
from turtlesim.msg import Pose
from geometry_msgs.msg import Twist

class gotolocationNode(Node):
    def __init__(self):
        super().__init__("go_to_loc_node")
        self.pose_thresholed = 0.1
        self.target_x = 7.5 #0.0-11.0 [info: defult loc x -5.5]
        self.target_y = 3.5 #0.0-11.0 [info: defult loc x -5.5]

        self.publisher_ = self.create_publisher(Twist, "/turtle1/cmd_vel", 10)
        self.subscriber_ = self.create_subscription(Pose, "/turtle1/pose", self.callback_turtle_pose,10)
        self.timer = self.create_timer(1, self.turtle_controller)

        self.get_logger().info("go to location Node has been started")
    
    def callback_turtle_pose(self, msg):
        self.pose_ = msg

    def turtle_controller(self):
        msg = Twist()
        dist_x = self.target_x - self.pose_.x
        dist_y = self.target_y - self.pose_.y
        distance = math.sqrt(dist_x**2 + dist_y**2)
        target_theta = math.atan2(dist_y, dist_x)

        if (target_theta - self.pose_.theta) > self.pose_thresholed:
            msg.angular.z = (target_theta - self.pose_.theta) 

        else:
            if distance >= self.pose_thresholed:
               msg.linear.x = distance
            else:
                msg.linear.x = 0.0
                self.get_logger().info("success !")


        self.publisher_.publish(msg)

        

def main(args=None):
    rclpy.init(args=args)
    node = gotolocationNode()
    rclpy.spin(node)
    rclpy.shutdown()


if __name__ == "__main__":
    main()
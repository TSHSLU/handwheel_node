import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
import evdev
from evdev import InputDevice, ecodes, categorize



class HandwheelNode(Node):
    def __init__(self):
        super().__init__('minimal_pulblisher')
        self.pub = self.create_publisher(Twist,'/cnc/jog_step',10)
        broadcast_period = 0.05 #timer -> 20Hz
        self.timer = self.create_timer(broadcast_period, self.poll)
        self.i = 0

    def poll(self):
        msg = Twist()


        #handwheel code goes here 

        self.pub.publish(msg)
        self.i += 1












def main(args):
    print('Hi from handwheel.')
    rclpy.init(args=args)

    publisher = HandwheelNode()

    rclpy.spin(minimal_publisher)

    # Destroy the node explicitly
    # (optional - otherwise it will be done automatically
    # when the garbage collector destroys the node object)
    minimal_publisher.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()

import rclpy
from rclpy.node import Node
from ros_gz_interfaces.msg import Contacts
from geometry_msgs.msg import WrenchStamped

pub = None

def received(msg):
    print('contact received')
    n_cont = len(msg.contacts)
    print('contacts: ', n_cont)

    fx= 0.0
    fy= 0.0
    fz= 0.0

    for contact in msg.contacts:
        n_wrenches = len(contact.wrenches)
        print('points: ', n_wrenches)

        for wren in contact.wrenches:
            f = wren.body_1_wrench.force
            fx = fx + f.x
            fy = fy + f.y
            fz = fy + f.z 

    print('Total force: ', fx, fy, fz)

    total = WrenchStamped()
    total.header = msg.header
    total.wrench.force.x  = fx
    total.wrench.force.y  = fy
    total.wrench.force.z  = fz
    pub.publish(total)

def main():
    global pub
    rclpy.init()

    node = Node('sum_contacts')
    node.create_subscription(Contacts, '/hull_contact_sensor', received, 10)
    pub = node.create_publisher(WrenchStamped, '/force_hull', 10)
    print('node on, waiting contact.')
    rclpy.spin(node)

if __name__ == '__main__':
    main()
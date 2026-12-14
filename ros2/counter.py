"""A private, localhost-only integer exercise with no hardware interfaces."""
import os,sys,time
from std_msgs.msg import Int32
from rclpy.serialization import serialize_message,deserialize_message
samples=[1,2,3,4,5]
if sys.argv[1:]==['--offline']:
    values=[deserialize_message(serialize_message(Int32(data=n)),Int32).data for n in samples]
else:
    import rclpy
    rclpy.init()
    node=rclpy.create_node('lab_demo_'+str(os.getpid()))
    values=[]
    try:
        pub=node.create_publisher(Int32,'~/numbers',10)
        sub=node.create_subscription(Int32,'~/numbers',lambda m:values.append(m.data),10)
        end=time.monotonic()+10
        while not pub.get_subscription_count() and time.monotonic()<end:
            rclpy.spin_once(node,timeout_sec=.05)
        for n in samples:pub.publish(Int32(data=n))
        while len(values)<len(samples) and time.monotonic()<end:
            rclpy.spin_once(node,timeout_sec=.05)
    finally:
        node.destroy_node()
        rclpy.shutdown()
if values!=samples:raise RuntimeError(values)
print('PASS Int32',values)

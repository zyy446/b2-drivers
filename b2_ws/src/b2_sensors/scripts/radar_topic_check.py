#!/usr/bin/env python3
import sys
import time

import rospy
import rostopic


def wait_for_topic_class(topic, timeout_s):
    deadline = time.time() + timeout_s
    while not rospy.is_shutdown() and time.time() < deadline:
        topic_class, real_topic, _ = rostopic.get_topic_class(topic, blocking=False)
        if topic_class is not None:
            return topic_class, real_topic
        rospy.sleep(0.2)
    return None, topic


def describe_header(msg):
    header = getattr(msg, "header", None)
    if header is None:
        return "no header field"
    return "frame_id=%s stamp=%s.%09d seq=%s" % (
        header.frame_id,
        header.stamp.secs,
        header.stamp.nsecs,
        header.seq,
    )


def check_topic(topic, timeout_s, hz_window_s):
    if not topic:
        return True

    rospy.loginfo("Checking topic: %s", topic)
    topic_class, real_topic = wait_for_topic_class(topic, timeout_s)
    if topic_class is None:
        rospy.logerr("Topic did not appear within %.1fs: %s", timeout_s, topic)
        return False

    rospy.loginfo("Resolved %s as %s", topic, topic_class._type)

    try:
        first_msg = rospy.wait_for_message(real_topic, topic_class, timeout=timeout_s)
    except rospy.ROSException as exc:
        rospy.logerr("No message received from %s within %.1fs: %s", real_topic, timeout_s, exc)
        return False

    rospy.loginfo("First message header on %s: %s", real_topic, describe_header(first_msg))

    count = 0

    def cb(_msg):
        nonlocal_count[0] += 1

    nonlocal_count = [0]
    sub = rospy.Subscriber(real_topic, topic_class, cb, queue_size=50)
    rospy.sleep(hz_window_s)
    sub.unregister()
    count = nonlocal_count[0]

    if hz_window_s > 0:
        rospy.loginfo("Approx frequency on %s: %.2f Hz over %.1fs", real_topic, count / hz_window_s, hz_window_s)
    return count > 0


def main():
    rospy.init_node("radar_topic_check", anonymous=False)

    point_topic = rospy.get_param("~point_topic", "")
    imu_topic = rospy.get_param("~imu_topic", "")
    timeout_s = float(rospy.get_param("~timeout_s", 10.0))
    hz_window_s = float(rospy.get_param("~hz_window_s", 5.0))
    required_imu = bool(rospy.get_param("~required_imu", False))

    ok = check_topic(point_topic, timeout_s, hz_window_s)
    if imu_topic:
        imu_ok = check_topic(imu_topic, timeout_s, hz_window_s)
        ok = ok and (imu_ok or not required_imu)

    if ok:
        rospy.loginfo("Radar topic check passed.")
        return 0

    rospy.logerr("Radar topic check failed.")
    return 1


if __name__ == "__main__":
    sys.exit(main())


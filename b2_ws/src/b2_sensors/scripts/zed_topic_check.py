#!/usr/bin/env python3
import sys
import time
import rospy
import rostopic


def published_topic_names():
    published = rostopic.get_topic_list()
    if isinstance(published, tuple):
        published = published[0]
    return {topic[0] for topic in published}


def wait_and_check(point_topic, depth_topic, image_topic, timeout_s, hz_window_s):
    start = time.time()
    topics_found = {"point": False, "depth": False, "image": False}

    while time.time() - start < timeout_s:
        names = published_topic_names()

        if point_topic in names and not topics_found["point"]:
            rospy.loginfo("Point cloud topic found: %s", point_topic)
            topics_found["point"] = True
        if depth_topic in names and not topics_found["depth"]:
            rospy.loginfo("Depth topic found: %s", depth_topic)
            topics_found["depth"] = True
        if image_topic in names and not topics_found["image"]:
            rospy.loginfo("Image topic found: %s", image_topic)
            topics_found["image"] = True

        if all(topics_found.values()):
            break

        time.sleep(1.0)

    missing = [k for k, v in topics_found.items() if not v]
    if missing:
        rospy.logerr("Topics did not appear within %.1fs: %s",
                     timeout_s, [point_topic if m == "point" else depth_topic if m == "depth" else image_topic for m in missing])
        sys.exit(1)

    rospy.loginfo("Measuring point cloud frequency on %s ...", point_topic)
    try:
        from rostopic import ROSTopicHz
        hz = ROSTopicHz(hz_window_s)
        sub = rospy.Subscriber(point_topic, rospy.AnyMsg, hz.callback_hz)
        time.sleep(hz_window_s + 2.0)
        sub.unregister()

        result = hz.get_hz()
        if result is None:
            rospy.logerr("No messages received on %s", point_topic)
            sys.exit(1)
        rate, _, _, _, _ = result
        rospy.loginfo("Point cloud rate: %.3f Hz", rate)
    except Exception as e:
        rospy.logwarn("Frequency check failed: %s", e)

    rospy.loginfo("ZED topic check passed.")


if __name__ == "__main__":
    rospy.init_node("zed_topic_check", anonymous=True)

    point_topic = rospy.get_param("~point_topic", "")
    depth_topic = rospy.get_param("~depth_topic", "")
    image_topic = rospy.get_param("~image_topic", "")
    timeout_s = rospy.get_param("~timeout_s", 30.0)
    hz_window_s = rospy.get_param("~hz_window_s", 5.0)

    if not point_topic:
        rospy.logerr("~point_topic is required")
        sys.exit(1)

    wait_and_check(point_topic, depth_topic, image_topic, timeout_s, hz_window_s)

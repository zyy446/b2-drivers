# -*- coding: utf-8 -*-
"""Edit text in the template chrome slides (cover / TOC / closing).

Uses count-asserted string replacement so a missed target fails loudly
instead of silently producing wrong output. English subtitles use &amp;
(raw & is invalid XML).
"""
import os

D = r"F:\B2_drivers\outputs\demo-20260606-b2-progress\work\unpacked\ppt\slides"


def load(f):
    p = os.path.join(D, f)
    with open(p, encoding="utf-8") as fh:
        return p, fh.read()


def save(p, t):
    with open(p, "w", encoding="utf-8") as fh:
        fh.write(t)


# ---- slide1 : cover ----
p, t = load("slide1.xml")
assert t.count("西南交通大学演示模板") == 1
t = t.replace("西南交通大学演示模板", "宇树 B2 四足机器人")
assert t.count("SOUTHWEST  JIAOTONG  UNIVERSITY") == 1
t = t.replace("SOUTHWEST  JIAOTONG  UNIVERSITY", "ROS1 Noetic 二次开发 · 传感器阶段进度汇报")
assert t.count("<a:t>XXX</a:t>") == 2, t.count("<a:t>XXX</a:t>")
t = t.replace("<a:t>XXX</a:t>", "<a:t>2026-06-06</a:t>", 1)   # 时间
t = t.replace("<a:t>XXX</a:t>", "<a:t>项目组</a:t>", 1)         # 汇报人
save(p, t)
print("slide1 (cover) ok")

# ---- slide2 : TOC ----
p, t = load("slide2.xml")
titles = ["项目与进度总览", "雷达数据链路", "ZED 与关键问题", "策略与下一步"]
assert t.count("请输入您的标题") == 4, t.count("请输入您的标题")
for tt in titles:
    t = t.replace("请输入您的标题", tt, 1)
subs = ["Goals &amp; Progress", "Dual-LiDAR Pipeline",
        "ZED Cameras &amp; Blockers", "Strategy &amp; Next Steps"]
assert t.count("Please Enter Your Title Here") == 4
for ss in subs:
    t = t.replace("Please Enter Your Title Here", ss, 1)
save(p, t)
print("slide2 (TOC) ok")

# ---- slide5 : closing ----
p, t = load("slide5.xml")
assert t.count("<a:t>XXX</a:t>") == 2
t = t.replace("<a:t>XXX</a:t>", "<a:t>2026-06-06</a:t>", 1)
t = t.replace("<a:t>XXX</a:t>", "<a:t>项目组</a:t>", 1)
save(p, t)
print("slide5 (closing) ok")
print("done")

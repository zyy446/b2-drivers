# -*- coding: utf-8 -*-
"""Widen the 时间/汇报人 pills on cover (slide1) and closing (slide5) so the
full date '2026-06-06' fits. Pills were sized for 'XXX'. Re-centre the pair.

Idempotent-ish: keyed on the original x offsets; running twice is a no-op
(the old offsets are gone after the first run, count assert guards it).
"""
import os
import re

D = r"F:\B2_drivers\outputs\demo-20260606-b2-progress\work\unpacked\ppt\slides"
NEW_W = "2500000"
LX = "3476000"   # 汇报人 (left)
RX = "6216000"   # 时间 (right)

# (file, left_x, right_x) original offsets
PILLS = [
    ("slide1.xml", "4028658", "6276534"),
    ("slide5.xml", "4095893", "6343769"),
]


def widen(text, oldx, newx):
    pat = re.compile(r'(<a:off x=")' + oldx + r'(" y="3229026"/>\s*<a:ext cx=")1977154(")')
    new, n = pat.subn(r'\g<1>' + newx + r'\g<2>' + NEW_W + r'\g<3>', text)
    assert n == 1, f"expected 1 match for x={oldx}, got {n}"
    return new


for fname, ox_left, ox_right in PILLS:
    p = os.path.join(D, fname)
    with open(p, encoding="utf-8") as fh:
        t = fh.read()
    t = widen(t, ox_left, LX)
    t = widen(t, ox_right, RX)
    with open(p, "w", encoding="utf-8") as fh:
        fh.write(t)
    print(f"{fname} pills widened")
print("done")

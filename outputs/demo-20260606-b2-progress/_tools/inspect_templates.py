"""Inspect the 交大 templates: slide count + aspect ratio."""
import glob
import os

from pptx import Presentation
from pptx.util import Emu

D = r"F:\B2_drivers\00工作汇报通用型"

for f in sorted(glob.glob(os.path.join(D, "*.pptx"))):
    try:
        p = Presentation(f)
        w = Emu(p.slide_width).inches
        h = Emu(p.slide_height).inches
        r = w / h
        ratio = "16:9" if abs(r - 16 / 9) < 0.05 else ("4:3" if abs(r - 4 / 3) < 0.05 else f"{r:.2f}")
        print(f"{os.path.basename(f)}: {len(p.slides)} slides, {w:.1f}x{h:.1f}in ({ratio})")
    except Exception as e:
        print(f"{os.path.basename(f)}: ERROR {e}")

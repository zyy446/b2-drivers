"""Render each slide of a .pptx to PNG using the installed PowerPoint via COM.

Replacement for the skill's soffice+poppler pipeline (neither is installed here).
PowerPoint renders these 交大 templates more faithfully than LibreOffice anyway.

Usage:
    python render_pptx.py "<input.pptx>" "<output_dir>" [width_px]

Notes:
- Pass WINDOWS-style paths (e.g. F:\\B2_drivers\\foo.pptx), not /f/ msys paths.
- Outputs slide-01.png, slide-02.png, ... at the given pixel width (default 1600),
  height computed from the deck's aspect ratio.
"""

import os
import sys

import comtypes.client

# msoTriState
MSO_TRUE = -1
MSO_FALSE = 0


def main():
    if len(sys.argv) < 3:
        print("usage: render_pptx.py <input.pptx> <output_dir> [width_px]", file=sys.stderr)
        sys.exit(2)

    in_path = os.path.abspath(sys.argv[1])
    out_dir = os.path.abspath(sys.argv[2])
    width = int(sys.argv[3]) if len(sys.argv) > 3 else 1600

    if not os.path.isfile(in_path):
        print(f"Error: not found: {in_path}", file=sys.stderr)
        sys.exit(1)
    os.makedirs(out_dir, exist_ok=True)

    powerpoint = comtypes.client.CreateObject("PowerPoint.Application")
    powerpoint.Visible = MSO_TRUE  # PowerPoint refuses to run fully hidden
    deck = None
    try:
        # Open(FileName, ReadOnly, Untitled, WithWindow)
        deck = powerpoint.Presentations.Open(in_path, MSO_TRUE, MSO_FALSE, MSO_FALSE)
        sw = float(deck.PageSetup.SlideWidth)
        sh = float(deck.PageSetup.SlideHeight)
        height = int(round(width * sh / sw))
        n = deck.Slides.Count
        for i in range(1, n + 1):
            out = os.path.join(out_dir, f"slide-{i:02d}.png")
            deck.Slides(i).Export(out, "PNG", width, height)
            print(f"exported {out}")
        print(f"OK {n} slides -> {out_dir} ({width}x{height})")
    finally:
        if deck is not None:
            try:
                deck.Close()
            except Exception:
                pass
        try:
            powerpoint.Quit()
        except Exception:
            pass


if __name__ == "__main__":
    main()

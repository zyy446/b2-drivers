"""Make a labeled grid montage from slide-*.png files in a directory."""
import glob
import os
import sys

from PIL import Image, ImageDraw, ImageFont

PAD = 16
COLS = 3
LABEL_H = 28
TARGET_W = 460  # per-thumb width


def main():
    in_dir = os.path.abspath(sys.argv[1])
    out_path = os.path.abspath(sys.argv[2])
    cols = int(sys.argv[3]) if len(sys.argv) > 3 else COLS

    pngs = sorted(glob.glob(os.path.join(in_dir, "slide-*.png")))
    if not pngs:
        print(f"no slides in {in_dir}", file=sys.stderr)
        sys.exit(1)

    thumbs = []
    for p in pngs:
        img = Image.open(p).convert("RGB")
        h = int(TARGET_W * img.height / img.width)
        thumbs.append((os.path.basename(p), img.resize((TARGET_W, h), Image.LANCZOS)))

    tw, th = thumbs[0][1].size
    rows = (len(thumbs) + cols - 1) // cols
    cell_h = th + LABEL_H
    grid_w = cols * tw + (cols + 1) * PAD
    grid_h = rows * cell_h + (rows + 1) * PAD
    grid = Image.new("RGB", (grid_w, grid_h), "white")
    draw = ImageDraw.Draw(grid)
    try:
        font = ImageFont.truetype("arial.ttf", 18)
    except Exception:
        font = ImageFont.load_default()

    for i, (name, img) in enumerate(thumbs):
        r, c = divmod(i, cols)
        x = c * tw + (c + 1) * PAD
        y = r * cell_h + (r + 1) * PAD
        draw.text((x, y), name, fill="black", font=font)
        grid.paste(img, (x, y + LABEL_H))
        draw.rectangle([x, y + LABEL_H, x + tw - 1, y + LABEL_H + th - 1], outline="#888", width=1)

    grid.save(out_path, quality=90)
    print(f"OK -> {out_path} ({len(thumbs)} slides)")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Build a collab announcement graphic in the fixed combine template.

White 16:9 canvas (1600x900), the two projects' logos in black -- one on the
left, one on the right -- a small thin "x" in the middle, and a caption in
thin, wide-spaced capital letters underneath. The layout is fixed by design:
every collab graphic comes out in the same template, and the projects' own
logos carry the identity, not the frame.

Usage:
    python3 build_collab_v2.py --left zero-logo.png --right frog-logo.png \
        --text "G T Z   R A F F L E" --output frog-x-zero-gtz-raffle-1600x900.png

Requires Pillow and NumPy, and the DejaVu fonts (standard on most Linux
systems, at /usr/share/fonts/truetype/dejavu).
"""

import argparse
import os

import numpy as np
from PIL import Image, ImageDraw, ImageFont

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
W, H = 1600, 900


def trim(img, thresh=250):
    """Crop a black-on-white logo to its non-white bounding box."""
    gray = img.convert("L")
    a = np.array(gray)
    mask = a < thresh
    ys, xs = mask.nonzero()
    if len(xs) == 0:
        return img
    return img.crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1))


def fit(img, max_h=460, max_w=460):
    """Scale an image to fit inside a box, keeping its aspect ratio."""
    w, h = img.size
    s = min(max_w / w, max_h / h)
    return img.resize((int(w * s), int(h * s)), Image.LANCZOS)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--left", required=True, help="logo image placed on the left")
    parser.add_argument("--right", required=True, help="logo image placed on the right")
    parser.add_argument("--text", default="G T Z   R A F F L E",
                        help="caption under the logos, already letterspaced")
    parser.add_argument("--output", default="collab-1600x900.png",
                        help="where to write the finished PNG")
    args = parser.parse_args()

    canvas = Image.new("RGB", (W, H), "white")
    draw = ImageDraw.Draw(canvas)

    left = Image.open(args.left).convert("RGB")
    right = Image.open(args.right).convert("RGB")
    left_t = trim(left)
    right_t = trim(right)
    left_s = fit(left_t, 460, 460)
    right_s = fit(right_t, 460, 460)

    cy = 400
    # Left logo centre x=480, right logo centre x=1120, both centred on cy.
    left_cx = 480
    right_cx = 1120
    canvas.paste(left_s, (left_cx - left_s.width // 2, cy - left_s.height // 2))
    canvas.paste(right_s, (right_cx - right_s.width // 2, cy - right_s.height // 2))

    # Small x in the middle.
    font_x = ImageFont.truetype(os.path.join(FONT_DIR, "DejaVuSans.ttf"), 72)
    draw.text((800, cy), "×", font=font_x, fill="black", anchor="mm")

    # Caption in thin, wide-spaced capitals.
    font_text = ImageFont.truetype(os.path.join(FONT_DIR, "DejaVuSans.ttf"), 48)
    draw.text((800, 755), args.text, font=font_text, fill="black", anchor="mm")

    canvas.save(args.output, "PNG")
    print(args.output, canvas.size)


if __name__ == "__main__":
    main()

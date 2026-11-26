# Collab Graphic Builder

A small image tool that builds a collaboration announcement graphic in a
fixed template: a white 16:9 canvas (1600×900), the two projects' logos in
black, one on the left and one on the right, a small thin "×" in the middle,
and a caption in thin, wide-spaced capital letters underneath. Python, Pillow
and NumPy. It is the tool behind the collab graphics I post on X.

## What it does

Given two logo images, it:

1. **Trims** each logo to its non-white bounding box (any pixel darker than
   250 on a 0–255 grey scale counts), so logos with big white margins sit
   tight.
2. **Fits** each logo inside a 460×460 box, keeping its aspect ratio, with
   high-quality (LANCZOS) resizing.
3. **Places** the left logo centred at x=480 and the right logo at x=1120,
   both vertically centred at y=400.
4. **Draws** a thin "×" in the middle (DejaVu Sans, 72 pt) and the caption
   underneath in thin, wide-spaced capitals (DejaVu Sans, 48 pt, centred at
   y=755).

The layout is fixed by design — every collab graphic comes out in the same
template, which is the point: the projects' own logos carry the identity,
not the frame.

## How to run it

Python 3 with Pillow and NumPy, and the DejaVu fonts (standard on most
Linux systems, at `/usr/share/fonts/truetype/dejavu`):

```sh
pip install pillow numpy
python3 build_collab_v2.py --left zero-logo.png --right frog-logo.png \
    --text "G T Z   R A F F L E" --output frog-x-zero-gtz-raffle-1600x900.png
```

- `--left` — the logo that goes on the left (required).
- `--right` — the logo that goes on the right (required).
- `--text` — the caption under the logos, already letterspaced
  (default: `G T Z   R A F F L E`).
- `--output` — where to write the PNG (default: `collab-1600x900.png`).

The logos themselves are the projects' own artwork, so they are not in
this repository — bring two logo images (black-on-white works best, since
the trim step keys on white).

## What it was used for

This is the builder that made the Frog × ZER0 "GTZ RAFFLE" graphic
(1600×900) for the whitelist raffle I ran as ZER0's community manager —
the same template I use for collab announcements on X.

## License

MIT. See `LICENSE`.

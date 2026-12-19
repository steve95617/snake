"""Draw the 貪食蛇 app icons: midnight enamel ground, one scarlet line with a
rounded right-angle bend and a station tick, heading for a porcelain interchange.

Run: python3 tools/make_icons.py   (needs Pillow). Writes PNGs into icons/.
Origin: drawn in code by this script; no generated or stock imagery.
"""
from pathlib import Path
from PIL import Image, ImageDraw, PngImagePlugin

ENAMEL = (11, 18, 48)
SCARLET = (226, 29, 45)
PORCELAIN = (245, 245, 242)
OUT = Path(__file__).resolve().parent.parent / "public" / "icons"
S = 2048  # master size, scaled down with antialiasing


def dot(d, x, y, r, fill):
    d.ellipse([x - r, y - r, x + r, y + r], fill=fill)


def draw(span):
    """span: fraction of the canvas the artwork occupies (smaller for maskable)."""
    img = Image.new("RGB", (S, S), ENAMEL)
    d = ImageDraw.Draw(img)
    k = S * span
    ox = (S - k) / 2 + 0.16 * k   # artwork spans ~0.68k wide; centre it
    oy = (S - k) / 2 + 0.03 * k
    w = k * 0.16          # line width
    r = k * 0.2           # bend radius (centre line)

    x0, y = ox + 0.06 * k, oy + 0.80 * k     # line start (left)
    bx = ox + 0.62 * k                         # bend x
    y_end = oy + 0.40 * k                      # vertical leg end

    # horizontal leg, bend, vertical leg
    d.line([(x0, y), (bx - r, y)], fill=SCARLET, width=round(w))
    cx, cy = bx - r, y - r
    rr = r + w / 2
    d.arc([cx - rr, cy - rr, cx + rr, cy + rr], 0, 90, fill=SCARLET, width=round(w))
    d.line([(bx, y - r), (bx, y_end)], fill=SCARLET, width=round(w))
    dot(d, x0, y, w / 2, SCARLET)
    dot(d, bx, y_end, w / 2, SCARLET)

    # station tick across the horizontal leg
    tx = ox + 0.30 * k
    tw = w * 0.32
    reach = w * 0.78
    d.line([(tx, y - reach), (tx, y + reach)], fill=PORCELAIN, width=round(tw))
    dot(d, tx, y - reach, tw / 2, PORCELAIN)
    dot(d, tx, y + reach, tw / 2, PORCELAIN)

    # the train: porcelain dot at the leading end
    dot(d, bx, y_end, w * 0.3, PORCELAIN)

    # interchange ring ahead of the line
    ix, iy = bx, oy + 0.13 * k
    ro = k * 0.13
    rw = k * 0.06
    dot(d, ix, iy, ro, PORCELAIN)
    dot(d, ix, iy, ro - rw, ENAMEL)
    return img


def main():
    OUT.mkdir(exist_ok=True)
    regular = draw(0.74)
    maskable = draw(0.56)  # keeps the artwork inside the 80% safe zone
    meta = PngImagePlugin.PngInfo()
    meta.add_text("Source", "tools/make_icons.py (drawn in code)")
    for name, img, px in [
        ("icon-192.png", regular, 192),
        ("icon-512.png", regular, 512),
        ("icon-maskable-512.png", maskable, 512),
        ("apple-touch-icon.png", maskable, 180),
    ]:
        img.resize((px, px), Image.LANCZOS).save(OUT / name, optimize=True, pnginfo=meta)
        print("wrote", OUT / name)


if __name__ == "__main__":
    main()

"""Night prints of the etchings: the cobalt-on-cream plates in src/assets/art printed again in cream
ink on navy paper, like a silver engraving. Ink density becomes cream line, the paper becomes the
page's navy, so the faded edges still melt into the page. The G1 gets a navy body under cream lines.

Run from the repo root: python3 scripts/night-art.py  (needs Pillow and NumPy)
Writes src/assets/art/<name>-night.jpg and src/assets/art/g1-night.png.
"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

ART = Path(__file__).resolve().parent.parent / "src/assets/art"
GROUND = np.array([0x0B, 0x14, 0x30]) / 255  # --bg
LINE = np.array([0xE9, 0xDF, 0xC4]) / 255  # a step under --ink, so type stays the brightest thing
PAPER_L = 0.947  # luminance of the plates' cream paper (246, 242, 231)
DARK_L = 0.30  # the densest ink
AMOUNT = 0.8  # the hero plate; the scenery strips between sections print lighter still
GAMMA = 0.9


def luminance(rgb):
    return 0.2126 * rgb[..., 0] + 0.7152 * rgb[..., 1] + 0.0722 * rgb[..., 2]


def plate(name, foot=0.0, amount=AMOUNT):
    """foot: the share of the plate's height, at the bottom, that fades out into the page."""
    rgb = np.asarray(Image.open(ART / f"{name}.jpg").convert("RGB")).astype(float) / 255
    ink = np.clip((PAPER_L - luminance(rgb)) / (PAPER_L - DARK_L), 0, 1) ** GAMMA * amount
    if foot:
        h = ink.shape[0]
        t = np.clip((np.arange(h) / (h - 1) - (1 - foot)) / foot, 0, 1)
        ink *= (1 - t * t * (3 - 2 * t))[:, None]
    out = GROUND + (LINE - GROUND) * ink[..., None]
    Image.fromarray((out * 255).round().astype("uint8")).save(ART / f"{name}-night.jpg", quality=90, optimize=True)


def robot():
    """The G1 PNG is ink only (alpha is line density). Fill its silhouette with navy, lines in cream."""
    alpha = Image.open(ART / "g1.png").convert("RGBA").split()[3]
    pad = 12
    a = Image.new("L", (alpha.width + 2 * pad, alpha.height + 2 * pad), 0)
    a.paste(alpha, (pad, pad))
    mask = a.point(lambda v: 255 if v > 10 else 0).filter(ImageFilter.MaxFilter(5))
    # Flood the outside, and the gap between the legs, which the dilation closes off.
    for seed in [(0, 0), (110 + pad, 330 + pad)]:
        if mask.getpixel(seed) == 0:
            ImageDraw.floodfill(mask, seed, 128)
    body = mask.point(lambda v: 0 if v == 128 else 255).filter(ImageFilter.MinFilter(5)).filter(ImageFilter.GaussianBlur(0.6))
    body = np.asarray(body).astype(float) / 255
    ink = np.asarray(a).astype(float) / 255
    colour = GROUND + (LINE - GROUND) * ink[..., None]
    rgba = np.concatenate([colour, np.maximum(body, ink)[..., None]], -1)
    img = Image.fromarray((rgba * 255).round().astype("uint8"))
    img.crop(img.getbbox()).save(ART / "g1-night.png", optimize=True)


# The Quad's lawn runs to the plate's edge; on navy it fades out above the name instead, and
# darkens under the walkway so the G1 stands out on it.
plate("quad", foot=0.32)
plate("dish", amount=0.76)
for name in ["scene-palmdrive", "scene-arcade", "scene-library"]:
    plate(name, amount=0.7)
robot()
print("night prints written to", ART)

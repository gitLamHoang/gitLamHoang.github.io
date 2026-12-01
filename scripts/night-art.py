"""Night prints of the etchings: the cobalt-on-cream plates in src/assets/art printed again in cream
ink on navy paper, like a silver engraving. Ink density becomes cream line, the paper becomes the
page's navy, so the faded edges still melt into the page. The Quad's plate also gets the G1, lying
on its stomach in the lawn reading a book (g1-reading.jpg), printed into the plate itself. The AUV
plate (auv.jpg) is printed deeper, so its water sinks back and the vehicle's line work glows.

Run from the repo root: python3 scripts/night-art.py  (needs Pillow and NumPy)
Writes src/assets/art/<name>-night.jpg.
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


def ink_of(name, amount):
    rgb = np.asarray(Image.open(ART / name).convert("RGB")).astype(float) / 255
    return np.clip((PAPER_L - luminance(rgb)) / (PAPER_L - DARK_L), 0, 1) ** GAMMA * amount


def figure(name, width, amount):
    """A figure etched on plain paper: its ink, and a mask of its body (paper inside its outline),
    both cropped to the figure and scaled to `width`. The mask fades out along the figure's
    bottom edge, so the lawn's own grass shows through where it touches the ground."""
    ink = ink_of(name, amount)
    solid = Image.fromarray(((ink > 0.06) * 255).astype("uint8"))
    left, top, right, bottom = solid.getbbox()
    pad = 16
    left, top = max(0, left - pad), max(0, top - pad)
    right, bottom = min(ink.shape[1], right + pad), min(ink.shape[0], bottom + pad)
    ink = ink[top:bottom, left:right]
    mask = Image.fromarray(((ink > 0.06) * 255).astype("uint8")).filter(ImageFilter.MaxFilter(9))
    ImageDraw.floodfill(mask, (0, 0), 128)
    mask = mask.point(lambda v: 0 if v == 128 else 255).filter(ImageFilter.MinFilter(9)).filter(ImageFilter.GaussianBlur(1.2))
    mask = np.asarray(mask).astype(float) / 255
    h = mask.shape[0]
    ramp = np.clip((np.arange(h) / (h - 1) - 0.84) / 0.16, 0, 1)
    mask *= (1 - ramp)[:, None]
    size = (width, round(width * h / ink.shape[1]))
    scale = lambda a: np.asarray(Image.fromarray(a.astype("float32")).resize(size, Image.LANCZOS))
    return np.clip(scale(ink), 0, 1), np.clip(scale(mask), 0, 1)


def plate(name, foot=0.0, amount=AMOUNT, inset=None):
    """foot: the share of the plate's height, at the bottom, that fades out into the page.
    inset: a figure to print into the plate after the fade: (file, width, centre x, ground y)."""
    ink = ink_of(f"{name}.jpg", amount)
    h = ink.shape[0]
    fade = np.ones(h)
    if foot:
        t = np.clip((np.arange(h) / (h - 1) - (1 - foot)) / foot, 0, 1)
        fade = 1 - t * t * (3 - 2 * t)
        ink *= fade[:, None]
    if inset:
        file, width, cx, ground = inset
        fig, body = figure(file, width, amount)
        fh = fig.shape[0]
        y0, x0 = ground - fh, cx - fig.shape[1] // 2
        # The figure stays crisp; only its own grass, along the bottom edge, takes the lawn's fade.
        w = np.clip((np.arange(fh) / (fh - 1) - 0.8) / 0.2, 0, 1)
        fig *= (1 - w * (1 - fade[y0:ground]))[:, None]
        region = ink[y0:ground, x0 : x0 + fig.shape[1]]
        ink[y0:ground, x0 : x0 + fig.shape[1]] = np.clip(region * (1 - body) + fig, 0, 1)
    out = GROUND + (LINE - GROUND) * ink[..., None]
    Image.fromarray((out * 255).round().astype("uint8")).save(ART / f"{name}-night.jpg", quality=90, optimize=True)


def deep(name):
    """A plate whose water is a dense mid-tone: mid-tones sink and only dense line work stays bright,
    and the plate fades out on every edge, softly at the left where a caption sits over it."""
    rgb = np.asarray(Image.open(ART / f"{name}.jpg").convert("RGB")).astype(float) / 255
    lum = luminance(rgb)
    paper = np.percentile(lum, 97)
    ink = np.clip(np.clip((paper - lum) / (paper - DARK_L), 0, 1) ** 1.9 * 1.15, 0, 0.9)
    ss = lambda t: t * t * (3 - 2 * t)
    y = np.linspace(0, 1, ink.shape[0])
    x = np.linspace(0, 1, ink.shape[1])
    fy = ss(np.clip((y - 0.13) / 0.14, 0, 1)) * ss(np.clip((0.86 - y) / 0.16, 0, 1))
    fx = ss(np.clip((x - 0.02) / 0.4, 0, 1)) * ss(np.clip((1 - x) / 0.09, 0, 1))
    ink *= fy[:, None] * fx[None, :]
    out = GROUND + (LINE - GROUND) * ink[..., None]
    Image.fromarray((out * 255).round().astype("uint8")).save(ART / f"{name}-night.jpg", quality=90, optimize=True)


# The Quad's lawn runs to the plate's edge; on navy it fades out above the name instead. The G1
# reads in the lawn in front of Memorial Church, where every crop of the hero keeps it in view.
plate("quad", foot=0.2, inset=("g1-reading.jpg", 330, 1030, 818))
plate("dish", amount=0.76)
for name in ["scene-arcade", "scene-library"]:
    plate(name, amount=0.7)
deep("auv")
print("night prints written to", ART)

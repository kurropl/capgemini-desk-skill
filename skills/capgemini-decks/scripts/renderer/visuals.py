"""Visual layer for the Capgemini themes: smooth gradient-mesh backgrounds, full-bleed image panels, rhythm.

Design direction (see references/design-direction.md): scale and contrast carry the slide, not ornament.
No pixel textures, no boxes inside boxes: a slide is either an editorial white page, or a full-bleed dark one.

A slide picks its look with an optional `visual` object:

    "visual": {
      "background": "light" | "tint" | "dark" | "gradient",
      "band": true | false,                       # gradient header band behind the title (light slides, default on)
      "mark": true | false,                       # short brand gradient bar at the top edge (light slides)
      "image": {"src": "generated:night | generated:deep | generated:dawn | <path to a photo>",
                "width": 4.2, "caption": "short label", "treatment": "gradient | blue | none"}
    }

The image is a full-bleed panel on the right edge, full height; the content narrows to make room.
`meta.visual = "clean"` turns the automatic rhythm off (an explicit `visual` still applies).
"""
import hashlib
import os
import random
import shutil
import tempfile

from pptx.util import Inches

from . import capgemini as cg

try:
    from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageOps
except ImportError:
    Image = None

PPI = 96
BAND_H = 1.38
_TMP = {"dir": None}
NOISE_ROLES = ("cover", "section_divider", "appendix_divider")

# palettes: base gradient (left color, right color) and glows (cx, cy, radius as share of the long side, color, opacity)
MESH = {
    "night": {"base": ("#0B1230", "#121A38"), "glows": [(0.92, 1.0, 0.55, "#0058AB", 0.85), (0.98, 0.95, 0.30, "#1DB8F2", 0.55), (1.0, 0.62, 0.20, "#00D5D0", 0.18)]},
    "deep": {"base": ("#0B1230", "#0E2A63"), "glows": [(0.85, 0.15, 0.55, "#0058AB", 0.95), (1.0, 0.0, 0.34, "#1DB8F2", 0.70), (0.72, 1.05, 0.35, "#0058AB", 0.60), (0.55, 0.05, 0.18, "#00D5D0", 0.22)]},
    "dawn": {"base": ("#0B1230", "#0058AB"), "glows": [(1.0, 0.85, 0.62, "#1DB8F2", 0.95), (0.80, 1.05, 0.40, "#00D5D0", 0.35), (0.75, 0.30, 0.45, "#0058AB", 0.90), (0.0, 0.0, 0.45, "#121A38", 0.9)]},
}


def _dir():
    if not _TMP["dir"]:
        _TMP["dir"] = tempfile.mkdtemp(prefix="hym_vis_")
    return _TMP["dir"]


def cleanup():
    if _TMP["dir"]:
        shutil.rmtree(_TMP["dir"], ignore_errors=True)
        _TMP["dir"] = None


def dark_tokens(tok):
    """Playbook dark theme: Midnight Blue background, G1 text, Light Blue accents, greyscale for the rest."""
    t = dict(tok)
    t.update({
        "title": "#FFFFFF", "text": "#E4E8EC", "muted": "#ADB8C2", "gray_dark": "#ADB8C2", "gray_mid": "#707C8F",
        "gray_light": "#4B5972", "rule": "#3A476B", "placeholder": "#8793A8", "panel": "#1B2650", "white": "#FFFFFF",
        "primary": "#0058AB", "highlight": "#1DB8F2", "other_bars": "#4B5972", "sidebar": "#1B2650",
        "sidebar_text": "#FFFFFF", "big_number": "#1DB8F2", "dark_sidebar": True, "on_dark": True,
    })
    return t


# ------------------------------------------------------------------ generated imagery

def mesh_png(kind, w_in, h_in, seed=1):
    """Smooth gradient mesh in the brand blues: a base gradient plus soft blurred glows and a touch of grain
    (the grain stops banding on projectors). Opaque JPEG."""
    key = hashlib.md5(f"{kind}{w_in:.2f}{h_in:.2f}{seed}".encode()).hexdigest()[:10]
    path = os.path.join(_dir(), f"mesh_{kind}_{key}.jpg")
    if os.path.exists(path):
        return path
    spec = MESH.get(kind, MESH["night"])
    W, H = max(64, int(w_in * PPI * 1.5)), max(64, int(h_in * PPI * 1.5))
    left, right = (cg._hex(c_) for c_ in spec["base"])
    row = Image.new("RGB", (W, 1))
    for x in range(W):
        f = x / max(1, W - 1)
        row.putpixel((x, 0), tuple(int(left[i] + (right[i] - left[i]) * f) for i in range(3)))
    img = row.resize((W, H))
    rnd = random.Random(seed)
    for cx, cy, r, col, op in spec["glows"]:
        jx, jy = rnd.uniform(-0.04, 0.04), rnd.uniform(-0.04, 0.04)
        layer = Image.new("L", (W, H), 0)
        rr = r * max(W, H)
        ImageDraw.Draw(layer).ellipse([(cx + jx) * W - rr, (cy + jy) * H - rr, (cx + jx) * W + rr, (cy + jy) * H + rr], fill=int(255 * op))
        layer = layer.filter(ImageFilter.GaussianBlur(rr * 0.55))
        img = Image.composite(Image.new("RGB", (W, H), col), img, layer)
    noise = Image.effect_noise((W, H), 18).convert("RGB")
    img = Image.blend(img, ImageChops.add(img, noise, scale=2.0, offset=-64), 0.10)
    img.save(path, quality=92)
    return path


def photo_png(src, w_in, h_in, treatment="gradient"):
    """Fit-crop a user photo to the panel; 'blue' = duotone through the brand gradient, 'gradient' = dark fade at the foot."""
    key = hashlib.md5(f"{src}{os.path.getmtime(src)}{w_in:.2f}{h_in:.2f}{treatment}".encode()).hexdigest()[:10]
    path = os.path.join(_dir(), f"photo_{key}.jpg")
    if os.path.exists(path):
        return path
    W, H = int(w_in * PPI * 1.6), int(h_in * PPI * 1.6)
    im = ImageOps.fit(Image.open(src).convert("RGB"), (W, H), Image.LANCZOS)
    if treatment == "blue":
        g = ImageOps.autocontrast(ImageOps.grayscale(im))
        lut = [cg._hex(cg.color_at(cg.GRADS["B"], v / 255)) for v in range(256)]
        im = Image.merge("RGB", [g.point([c_[k] for c_ in lut]) for k in range(3)])
    elif treatment == "gradient":
        ov = Image.new("L", (1, H))
        for y in range(H):
            ov.putpixel((0, y), int(255 * max(0.0, (y / H - 0.40) / 0.60) ** 1.4 * 0.9))
        ov = ov.resize((W, H))
        im = Image.composite(Image.new("RGB", (W, H), "#121A38"), im, ov)
    im.save(path, quality=90)
    return path


# ------------------------------------------------------------------ resolve what a slide gets

def resolve(spec, slide, tok):
    """Return the visual plan for a slide, or None when it gets no decoration."""
    role = slide.get("role")
    explicit = slide.get("visual") or {}
    rich = tok.get("cg") and spec.meta.get("visual") != "clean"
    if role in NOISE_ROLES or (not rich and not explicit):
        return None
    arch = slide.get("archetype")
    bg = explicit.get("background")
    if bg is None:
        if not rich:
            bg = "light"
        elif role in ("exec_summary", "end_page") or arch in ("cg-figures", "cg-dots"):
            bg = "dark"
        elif arch == "statement":
            bg = "gradient"
        else:
            bg = "light"
    band = explicit.get("band", bool(rich) and bg in ("light", "tint"))
    mark = explicit.get("mark", bool(rich) and bg in ("light", "tint") and not band)
    return {"background": bg, "mark": bool(mark), "band": bool(band) and bg in ("light", "tint"), "image": explicit.get("image"), "dark": bg in ("dark", "gradient"),
            "seed": sum(ord(ch) for ch in str(slide.get("id")))}


def panel_width(vis):
    img = (vis or {}).get("image")
    return float(img.get("width", 4.2)) if img else 0.0


# ------------------------------------------------------------------ drawing

def _pic(c, path, x, y, w, h, name):
    shp = c.slide.shapes.add_picture(path, Inches(x), Inches(y), Inches(w), Inches(h))
    shp.name = name
    return shp


def draw_background(c, vis, W, H, slide):
    """Full-bleed background, brand mark and the image panel. Called before the slide's own content."""
    bg = vis["background"]
    if bg == "dark":
        _pic(c, mesh_png("night", W, H, vis["seed"]), 0, 0, W, H, "background")
    elif bg == "gradient":
        _pic(c, mesh_png("deep", W, H, vis["seed"]), 0, 0, W, H, "background")
    elif bg == "tint":
        c.rect(0, 0, W, H, fill="#F3F4F7").name = "background"
    if vis.get("band"):  # gradient header band behind tracker + title: the title is drawn white on it
        bw = W - panel_width(vis)
        _pic(c, mesh_png("deep", bw, BAND_H, vis["seed"] + 7), 0, 0, bw, BAND_H, "header band")
    if vis["mark"]:
        cg.gradient_rect(c, 0.604, 0.0, 0.9, 0.07, "A", angle=0, name="brand mark")
    img = vis.get("image")
    if img:
        pw = panel_width(vis)
        src = img.get("src", "generated:dawn")
        if src.startswith("generated:"):
            path = mesh_png(src.split(":", 1)[1], pw, H, vis["seed"] + 3)
        else:
            path = photo_png(src, pw, H, img.get("treatment", "gradient"))
        _pic(c, path, W - pw, 0, pw, H, "image panel")
        if img.get("caption"):
            cg.prompt(c, W - pw + 0.4, H - 0.95, img["caption"], size=12, color="#FFFFFF", w=pw - 0.8)

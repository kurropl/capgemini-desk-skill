"""Capgemini object library (Visual Identity Playbook 2026).

Reusable brand objects drawn as native, editable shapes on the renderer's Canvas:
  paint / GRADS       the four corporate gradients (A contrast, B common, C dark, D bright)
  cursor / prompt     the 1:1.83 cursor and its all-caps prompt label
  progress_bar        gradient A bar, bottom aligned (one of the three allowed positions)
  cover               cover on a gradient, title white + subtitle Light Blue
  closing             "Make it real" closing slide
  steps / dots / figures / ring   chart objects from the presentation templates
  cards               rectangular cards (gradient bar, figure, header, text; one can be featured)
  (tables: the standard `table` body is restyled on capgemini themes: Midnight header, zebra rows)

Colors, gradient stops and the 1:1.83 cursor ratio are read off the playbook (pages 33-39, 60-64, 80).
Nothing here draws the logo: pass meta.logo_path (an official white PNG) and it is placed bottom right.
"""
import math
import os

from lxml import etree
from pptx.oxml.ns import qn
from pptx.util import Inches

NS_A = "http://schemas.openxmlformats.org/drawingml/2006/main"

MIDNIGHT, CAPG, LIGHT = "#121A38", "#0058AB", "#1DB8F2"
TURQ, LIME = "#00D5D0", "#8BEE9D"
G1, G2, G3, G6, G8 = "#F3F4F7", "#E4E8EC", "#CAD1D8", "#4B5972", "#121A38"
RAMP = ["#A3DEF5", "#75CDF0", "#50C4F2", "#1DB8F2", "#029CE8", "#1685DA", "#0D69BF", "#0058AB"]  # B3..B10

GRADS = {
    "A": [(0.0, "#121A38"), (0.40, "#0058AB"), (0.70, "#1DB8F2"), (1.0, "#00D5D0")],
    "B": [(0.0, "#121A38"), (0.50, "#0058AB"), (1.0, "#1DB8F2")],
    "C": [(0.0, "#121A38"), (0.45, "#121A38"), (1.0, "#0058AB")],
    "D": [(0.0, "#0058AB"), (1.0, "#1DB8F2")],
}


def _hex(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def _tohex(rgb_):
    return "#%02X%02X%02X" % tuple(max(0, min(255, int(round(v)))) for v in rgb_)


def color_at(stops, pos):
    pos = max(0.0, min(1.0, pos))
    for (p0, c0), (p1, c1) in zip(stops, stops[1:]):
        if pos <= p1:
            f = 0 if p1 == p0 else (pos - p0) / (p1 - p0)
            a, b = _hex(c0), _hex(c1)
            return _tohex([a[i] + (b[i] - a[i]) * f for i in range(3)])
    return stops[-1][1]


def luma(h):
    r, g, b = _hex(h)
    return (0.299 * r + 0.587 * g + 0.114 * b) / 255


def ink_on(fill):
    """White on dark fills, Midnight on light ones (AA either way)."""
    return "#FFFFFF" if luma(fill) < 0.55 else G8


def paint(shp, kind_or_stops, angle=90):
    """Gradient fill. angle 90 = top to bottom (dark on top), 0 = left to right."""
    stops = GRADS[kind_or_stops] if isinstance(kind_or_stops, str) else kind_or_stops
    spPr = shp._element.spPr
    for tag in ("a:solidFill", "a:noFill", "a:gradFill", "a:pattFill"):
        for e in spPr.findall(qn(tag)):
            spPr.remove(e)
    g = etree.Element(qn("a:gradFill"), rotWithShape="1")
    lst = etree.SubElement(g, qn("a:gsLst"))
    for pos, col in stops:
        gs = etree.SubElement(lst, qn("a:gs"), pos=str(int(pos * 100000)))
        etree.SubElement(gs, qn("a:srgbClr"), val=col.lstrip("#"))
    etree.SubElement(g, qn("a:lin"), ang=str(int(angle * 60000 % 21600000)), scaled="0")
    ln = spPr.find(qn("a:ln"))
    if ln is not None:
        ln.addprevious(g)
    else:
        spPr.append(g)
    return shp


def gradient_rect(c, x, y, w, h, kind="B", angle=90, name=None):
    shp = c.rect(x, y, w, h, fill="#121A38")
    paint(shp, kind, angle)
    if name:
        shp.name = name
    return shp


def cursor(c, x, y, h=0.18, color=LIGHT):
    """The cursor: always 1:1.83 (width:height)."""
    return c.rect(x, y, h / 1.83, h, fill=color)


def prompt(c, x, y, text, size=12, color=None, cursor_color=LIGHT, w=6.0):
    """Cursor + ALL CAPS label: the command-line prompt used for category titles and taglines."""
    h = size / 72 * 1.25
    cursor(c, x, y + (h - h * 0.9) / 2, h * 0.9, cursor_color)
    c.text(x + h * 0.9 / 1.83 + 0.1, y, w, h, text.upper(), size=size, color=color or c.t["text"], anchor="m", wrap=False)


def progress_bar(c, x, y, w, frac, h=0.07):
    """Gradient A bar, bottom aligned on the grid. frac = share of the grid width it covers."""
    frac = max(0.02, min(1.0, frac))
    return gradient_rect(c, x, y, w * frac, h, "A", angle=0, name="progress bar")


def _logo(c, meta, x, y, w):
    p = meta.get("logo_path")
    if p and os.path.exists(p):
        c.slide.shapes.add_picture(p, Inches(x), Inches(y), width=Inches(w))
        return True
    return False


def _mesh(c, kind, seed=1):
    from . import pptx_render as R
    from . import visuals
    W, H = R.G["slide_w"], R.G["slide_h"]
    shp = c.slide.shapes.add_picture(visuals.mesh_png(kind, W, H, seed), Inches(0), Inches(0), Inches(W), Inches(H))
    shp.name = "background"
    return shp


def cover(c, spec, slide, page_no):
    """Cover: smooth dawn mesh, very large Light-weight white title, Light Blue second line, footer line."""
    from . import pptx_render as R
    t, G = c.t, R.G
    meta = spec.meta
    W, H = G["slide_w"], G["slide_h"]
    _mesh(c, "dawn", 11)
    lx = 0.95
    title, sub = meta.get("title", ""), meta.get("subtitle", "")
    tw = W * 0.66
    prompt(c, lx, 0.85, meta.get("company_name") or "Capgemini", size=12, color="#FFFFFF")
    n = len(title)
    size = 64 if n <= 38 else 54 if n <= 60 else 46
    c.text(lx, 1.5, tw, 3.0, title, size=size, color="#FFFFFF", font=t["font_title"], anchor="b", line_spacing=0.95)
    if sub:
        c.text(lx, 4.75, tw, 1.0, sub, size=26, color=LIGHT, font=t["font_title"], line_spacing=1.0)
    c.line(lx, H - 1.2, W - lx, H - 1.2, color="#75CDF0", weight=0.5)
    left = [x for x in [meta.get("audience"), meta.get("date")] if x]
    if left:
        c.text(lx, H - 1.05, 8.0, 0.4, "   |   ".join(left), size=12, color="#FFFFFF")
    if meta.get("confidentiality"):
        c.text(lx, H - 0.72, 9.0, 0.4, meta["confidentiality"], size=10, color="#CAD1D8")
    _logo(c, meta, W - lx - 1.9, H - 1.05, 1.9)
    cl = meta.get("client_logo_path")
    if cl and os.path.exists(cl):  # client logo on a white pill, left of the Capgemini logo
        pill = c.rect(W - lx - 1.9 - 0.4 - 2.4, H - 1.12, 2.4, 0.72, fill="#FFFFFF", radius=0.36)
        pill.name = "client logo pill"
        c.slide.shapes.add_picture(cl, R.Inches(W - lx - 1.9 - 0.4 - 2.4 + 0.3), R.Inches(H - 1.12 + 0.1), height=R.Inches(0.52))


def section(c, spec, slide, page_no, rows, claim, sec):
    """Section divider: full-bleed deep mesh, giant ghost numeral, white title, Light Blue claim, tracker bottom left."""
    from . import pptx_render as R
    t, G, S = c.t, R.G, R.S
    W, H = G["slide_w"], G["slide_h"]
    _mesh(c, "deep", sum(ord(ch) for ch in str(slide.get("id"))))
    lx = 0.95
    num = str(sec.get("id", ""))
    c.text(W - 7.0, 0.1, 6.4, 5.6, num, size=280 if len(num) <= 1 else 200, color="#3E78C0", font=t["font_title"],
           align="r", anchor="t", line_spacing=0.8)
    prompt(c, lx, 0.85, "Section " + num, size=12, color="#FFFFFF")
    title = sec.get("title", "")
    c.text(lx, 2.3, W * 0.6, 1.9, title, size=54 if len(title) < 28 else 44, color="#FFFFFF", font=t["font_title"],
           anchor="b", line_spacing=0.95)
    if claim:
        c.text(lx, 4.5, W * 0.55, 1.4, claim, size=20, color=LIGHT, font=t["font_title"], line_spacing=1.1)
    sid = slide.get("section_id")
    if len(rows) > 6:  # many sections: one horizontal row of numbers, the current one named
        runs = []
        for s_id, lvl in rows:
            if lvl:
                continue
            cur = s_id in (sid, spec.top_of(sid))
            runs.append((("    " if runs else "") + (f"{s_id} {spec.label(s_id)}" if cur else str(s_id)),
                         {"color": "#FFFFFF" if cur else "#8FB3DE"}))
        c.text(lx, H - 0.85, W - 2 * lx - 1.0, 0.3, [runs], size=12)
    else:
        ty = H - 0.55 - 0.3 * len(rows)
        for s_id, lvl in rows:
            cur = s_id in (sid, spec.top_of(sid)) if lvl == 0 else s_id == sid
            c.text(lx + 0.3 * lvl, ty, 6.0, 0.28, f"{s_id}   {spec.label(s_id)}", size=11 - lvl,
                   color="#FFFFFF" if cur else "#8FB3DE")
            ty += 0.3
    c.text(W - 0.95 - 0.5, G["source_top"], 0.5, G["line_h"], str(page_no), size=S["source"], color="#CAD1D8", align="r")


def closing(c, spec, slide, page_no, claim="Make it real."):
    """Closing slide on gradient D with the brand claim (use only when the user asks for it)."""
    from . import pptx_render as R
    G = R.G
    W, H = G["slide_w"], G["slide_h"]
    gradient_rect(c, 0, 0, W, H, "D", angle=0, name="closing background")
    c.text(0, H / 2 - 0.6, W, 1.2, claim, size=60, color="#FFFFFF", font=c.t["font_title"], align="c", anchor="m")
    _logo(c, spec.meta, W / 2 - 0.95, H - 1.3, 1.9)


# ------------------------------------------------------------------ chart objects

def _ramp(n):
    if n == 1:
        return [RAMP[-1]]
    return [RAMP[round(i * (len(RAMP) - 1) / (n - 1))] for i in range(n)]


def _val(spec, it):
    v = spec.value(it["point"])
    return v if isinstance(v, (int, float)) else None


def steps(c, spec, slide, body, box):
    """Stepped bars (playbook p.80 'Simple bars'): touching columns climbing through the blue ramp, value in the
    foot of each bar, category name on top. Order is the order given."""
    from . import pptx_render as R
    x, y, w, h = box
    t = c.t
    items = body["items"]
    n = len(items)
    vals = [_val(spec, it) for it in items]
    mx = max([v for v in vals if v is not None] or [1])
    cols = _ramp(n)
    lab_h = 0.62
    bw = w / n
    top = y + lab_h + 0.1
    avail = h - lab_h - 0.1
    for i, it in enumerate(items):
        v = vals[i]
        frac = 0.25 if v is None else max(0.12, v / mx)
        bh = avail * frac
        bx = x + i * bw
        c.text(bx + 0.06, y, bw - 0.12, lab_h, it["label"], size=R.S["label"], color=t["muted"], anchor="b", line_spacing=1.0)
        b = c.rect(bx, top + avail - bh, bw - 0.03, bh, fill=cols[i])
        ink = ink_on(cols[i])
        c.text(bx + 0.1, top + avail - 0.55, bw - 0.2, 0.45, R.dp_fmt(spec, it["point"]), size=22, color=ink,
               font=t["font_title"], anchor="b")


def dots(c, spec, slide, body, box):
    """Bubbles (playbook p.80 '3 dots'): area proportional to the value, largest in Capgemini Blue, then Light Blue,
    then Turquoise; the value sits inside, the label under each."""
    from . import pptx_render as R
    x, y, w, h = box
    t = c.t
    items = body["items"]
    n = len(items)
    vals = [_val(spec, it) or 0.0 for it in items]
    mx = max(vals) or 1.0
    cell = w / n
    dmax = min(cell * 0.92, h - 0.9)
    order = sorted(range(n), key=lambda i: -vals[i])
    palette = [LIGHT, TURQ, "#1685DA", "#75CDF0"] if t.get("on_dark") else [CAPG, LIGHT, TURQ, "#1685DA"]
    col = {i: palette[r % len(palette)] for r, i in enumerate(order)}
    base_y = y + (h - 0.7 - dmax) / 2 + dmax
    for i, it in enumerate(items):
        d = dmax * math.sqrt(vals[i] / mx) if vals[i] else dmax * 0.3
        d = max(d, 0.9)
        cx = x + cell * (i + 0.5)
        circ = R.MSO_SHAPE.OVAL
        s = c.rect(cx - d / 2, base_y - d, d, d, fill=col[i], shape=circ)
        size = max(14, min(40, int(d * 22)))
        c.text(cx - d / 2, base_y - d, d, d, R.dp_fmt(spec, it["point"]), size=size, color=ink_on(col[i]),
               font=t["font_title"], align="c", anchor="m")
        c.text(cx - cell / 2 + 0.1, base_y + 0.12, cell - 0.2, 0.55, it["label"], size=R.S["header"], color=t["muted"], align="c", line_spacing=1.0)


def figures(c, spec, slide, body, box):
    """Multiple figures (playbook p.80): caption left, huge numeral right in Capgemini Blue, a rule between rows."""
    from . import pptx_render as R
    x, y, w, h = box
    t = c.t
    items = body["items"]
    n = len(items)
    rh = min(1.7, h / n)
    top = y + (h - rh * n) / 2
    for i, it in enumerate(items):
        yy = top + i * rh
        if i:
            c.line(x, yy, x + w, yy, color=t["rule"])
        c.text(x, yy + 0.15, w * 0.5, rh - 0.3, [[(it["caption"], {"color": t["title"] if t.get("on_dark") else G8, "size": R.S["header"] + 2})]] +
               ([[(it["detail"], {"color": t["muted"], "size": R.S["label"]})]] if it.get("detail") else []),
               anchor="m", line_spacing=1.05, space_after=4)
        c.text(x + w * 0.5, yy + 0.05, w * 0.5, rh - 0.1, R.dp_fmt(spec, it["point"]), size=min(66, int(rh * 40)),
               color=LIGHT if t.get("on_dark") else CAPG, font=t["font_title"], align="r", anchor="m")


def cards(c, spec, slide, body, box):
    """Rectangular cards (2-4): gradient bar on top, optional big figure, header, text. A card marked `featured`
    is filled with the brand gradient and its text turns white. Equal widths, one row."""
    from . import pptx_render as R
    x, y, w, h = box
    t = c.t
    items = body["items"]
    n = len(items)
    gap = 0.28
    cw = (w - gap * (n - 1)) / n
    dark = bool(t.get("on_dark"))
    ch = min(h, 4.0)
    top = y + (h - ch) / 2 if h - ch > 0.6 else y
    for i, it in enumerate(items):
        cx = x + i * (cw + gap)
        feat = bool(it.get("featured"))
        if feat:
            gradient_rect(c, cx, top, cw, ch, "B", angle=45, name="card featured")
            ink, sub = "#FFFFFF", "#E4F4FC"
        else:
            c.rect(cx, top, cw, ch, fill=t["panel"]).name = "card"
            gradient_rect(c, cx, top, cw, 0.09, "A", angle=0, name="card bar")
            ink, sub = t["title"], t["muted"]
        pad = 0.28
        yy = top + 0.35
        if it.get("tag"):
            prompt(c, cx + pad, yy, it["tag"], size=10, color=ink if feat else t["muted"],
                   cursor_color="#FFFFFF" if feat else LIGHT, w=cw - 2 * pad)
            yy += 0.4
        if True:  # figure when given, otherwise the card number
            num = R.dp_fmt(spec, it["point"]) if it.get("point") else f"{i + 1:02d}"
            c.text(cx + pad, yy, cw - 2 * pad, 0.95, num, size=54,
                   color="#FFFFFF" if feat else (LIGHT if dark else CAPG), font=t["font_title"], anchor="m")
            yy += 1.0
        tsz = R.S["header"] + 3
        hh = max(0.5, R._lines(it["title"], cw - 2 * pad, tsz) * tsz * 1.15 / 72 + 0.1)
        c.text(cx + pad, yy, cw - 2 * pad, hh, it["title"], size=tsz, color=ink, font=t["font_title"],
               line_spacing=1.0, anchor="t")
        yy += hh + 0.12
        if it.get("text"):
            c.text(cx + pad, yy, cw - 2 * pad, top + ch - yy - 0.2, it["text"], size=R.S["body"] - 1, color=sub,
                   line_spacing=1.1, anchor="t")


def gantt(c, spec, slide, body, box):
    """Schedule (offer planning): month chevrons on top, one row per activity. `group` rows are dark bars,
    `task` rows Light Blue bars; milestones are diamonds. start/end are month positions (0 = start of the first month)."""
    from . import pptx_render as R
    x, y, w, h = box
    t = c.t
    months = body["months"]
    rows = body["rows"]
    n = len(months)
    label_w = min(3.2, w * 0.27)
    gx = x + label_w
    cw = (w - label_w) / n
    head_h = 0.3
    for i, mname in enumerate(months):
        shp = c.rect(gx + i * cw, y, cw + 0.02, head_h, fill=t["primary"] if i % 2 == 0 else t["highlight"] if t.get("on_dark") else CAPG,
                     shape=R.MSO_SHAPE.PENTAGON)
        c.label_in(shp, str(mname), size=9, color="#FFFFFF", font=t["font_body"])
    top = y + head_h + 0.12
    rh = min(0.56, (h - head_h - 0.15) / max(1, len(rows)))
    for i in range(n + 1):  # month grid
        c.line(gx + i * cw, top - 0.04, gx + i * cw, top + rh * len(rows), color=t["rule"], weight=0.4)
    for r_i, r_ in enumerate(rows):
        yy = top + r_i * rh
        grp = r_.get("kind", "task") == "group"
        if grp:
            c.rect(x, yy + 0.02, w, rh - 0.04, fill=t["panel"])
        c.text(x + (0.08 if grp else 0.3), yy, label_w - 0.1, rh, r_["label"], size=11 if grp else 10.5,
               color=t["title"] if grp else t["text"], anchor="m", line_spacing=0.95)
        if r_.get("start") is not None and r_.get("end") is not None:
            bx = gx + r_["start"] * cw
            bw = max(0.12, (r_["end"] - r_["start"]) * cw)
            bar = c.rect(bx, yy + rh * 0.24, bw, rh * 0.52, fill=(t["primary"] if grp and not t.get("on_dark") else CAPG if grp else LIGHT), radius=rh * 0.26)
            bar.name = "gantt bar"
            if r_.get("note"):
                if bx + bw + 1.3 > x + w:
                    c.text(bx - 2.06, yy, 2.0, rh, r_["note"], size=9, color=t["muted"], anchor="m", align="r", wrap=False)
                else:
                    c.text(bx + bw + 0.06, yy, 1.2, rh, r_["note"], size=9, color=t["muted"], anchor="m", wrap=False)
        for ms in r_.get("milestones", []):
            d = rh * 0.5
            c.rect(gx + ms * cw - d / 2, yy + (rh - d) / 2, d, d, fill=t["title"] if not t.get("on_dark") else "#FFFFFF",
                   line="#FFFFFF" if not t.get("on_dark") else MIDNIGHT, weight=1, shape=R.MSO_SHAPE.DIAMOND).name = "milestone"


def tiers(c, spec, slide, body, box):
    """Governance in levels: a gradient block with the level number, forum + cadence, and what the level does."""
    from . import pptx_render as R
    x, y, w, h = box
    t = c.t
    items = body["items"]
    n = len(items)
    gap = 0.16
    rh = min(1.6, (h - gap * (n - 1)) / n)
    top = y + max(0, (h - (rh * n + gap * (n - 1))) / 2)
    bw = 2.5
    for i, it in enumerate(items):
        yy = top + i * (rh + gap)
        indent = 0.0
        blk = gradient_rect(c, x + indent, yy, bw, rh, "B" if i else "C", angle=0, name="tier block")
        c.text(x + 0.22, yy + 0.05, 0.9, rh - 0.1, str(i + 1), size=48, color="#FFFFFF", font=t["font_title"], anchor="m")
        c.text(x + 1.0, yy + 0.1, bw - 1.1, rh - 0.2, it["level"], size=R.S["header"], color="#FFFFFF", anchor="m", line_spacing=1.0)
        cx = x + bw + 0.3
        c.text(cx, yy + 0.08, 3.2, 0.4, it["forum"], size=R.S["header"] + 1, color=t["title"], font=t["font_title"], anchor="m")
        prompt(c, cx, yy + 0.55, it["cadence"], size=10, color=t["muted"], w=3.0)
        c.line(cx + 3.35, yy + 0.1, cx + 3.35, yy + rh - 0.1, color=t["rule"])
        c.text(cx + 3.55, yy, w - bw - 0.3 - 3.55, rh, it["text"], size=R.S["body"] - 1, color=t["text"], anchor="m", line_spacing=1.1)


def money(spec, point):
    """1234567 -> '1.234.567 €' (Spanish thousands separator); other units fall back to the engine's format."""
    from . import pptx_render as R
    v = spec.value(point)
    d = spec.dpoint(point)
    if isinstance(v, (int, float)) and d and d.get("unit") in ("€", "EUR"):
        txt = f"{abs(v):,.0f}".replace(",", ".") + " €"
        return ("\u2212" + txt) if v < 0 else txt
    return R.dp_fmt(spec, point)


def pricing(c, spec, slide, body, box):
    """Economic offer table: phase | concept | amount, group subtotals, then total rows. Every amount is a data point
    (so it appears in the sources workbook). Native, editable table."""
    from . import pptx_render as R
    from pptx.util import Pt
    x, y, w, h = box
    t = c.t
    rows = []  # (kind, phase, concept, point)
    for g in body["groups"]:
        for k, ln in enumerate(g["lines"]):
            rows.append(("line", g["name"] if k == 0 else None, ln["concept"], ln["point"]))
        if g.get("subtotal"):
            rows.append(("sub", None, g["subtotal"]["label"], g["subtotal"]["point"]))
    for tt in body.get("totals", []):
        rows.append(("total_hi" if tt.get("emphasis") else "total", None, tt["label"], tt["point"]))
    notes = body.get("notes", [])
    notes_h = 0.22 * len(notes)
    nrows = len(rows) + 1
    size = 11.0
    while size > 8.5 and (size * 1.2 / 72 + 0.1) * nrows + notes_h + 0.1 > h:
        size -= 0.5
    rh = min(0.36, max(size * 1.2 / 72 + 0.1, (h - notes_h - 0.15) / nrows))
    cols = body.get("columns", ["Fase", "Concepto", "Importe"])
    widths = [w * 0.22, w * 0.56, w * 0.22]
    gf = c.slide.shapes.add_table(nrows, 3, R.Inches(x), R.Inches(y), R.Inches(w), R.Inches(rh * nrows))
    tb = gf.table
    tblPr = tb._tbl.tblPr
    for attr in ("bandRow", "firstRow"):
        tblPr.set(attr, "0")
    st = tblPr.find(R.qn("a:tableStyleId"))
    if st is not None:
        st.text = "{2D5ABB26-0587-4C30-8999-92F81FD0307C}"
    for j, cw in enumerate(widths):
        tb.columns[j].width = R.Inches(cw)
    for i in range(nrows):
        tb.rows[i].height = R.Inches(rh)

    def put(cell, text, color, fill=None, align="l", sz=size):
        if fill:
            cell.fill.solid()
            cell.fill.fore_color.rgb = R.rgb(fill)
        else:
            cell.fill.background()
        cell.margin_left = cell.margin_right = R.Inches(0.1)
        cell.margin_top = cell.margin_bottom = R.Inches(0.015)
        cell.vertical_anchor = R.MSO_ANCHOR.MIDDLE
        tf = cell.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.alignment = {"l": R.PP_ALIGN.LEFT, "r": R.PP_ALIGN.RIGHT, "c": R.PP_ALIGN.CENTER}[align]
        r = p.add_run()
        r.text = text
        r.font.size = Pt(sz)
        r.font.bold = False
        r.font.name = t["font_body"]
        r.font.color.rgb = R.rgb(color)
        for side in "lrt":
            R._cell_border(cell, side, None)
        R._cell_border(cell, "b", t["rule"])

    for j, ctext in enumerate(cols):
        put(tb.cell(0, j), ctext, "#FFFFFF", fill=t["primary"], align="r" if j == 2 else "l")
    first_of = {}
    for i, (kind, phase, concept, point) in enumerate(rows, start=1):
        amount = money(spec, point)
        if kind == "line":
            fill = t["panel"] if (i % 2 == 0) else None
            put(tb.cell(i, 0), phase or "", t["title"], fill=fill)
            put(tb.cell(i, 1), concept, t["text"], fill=fill)
            put(tb.cell(i, 2), amount, t["text"], fill=fill, align="r")
            if phase:
                first_of[i] = i
        elif kind == "sub":
            for j, tx in enumerate(("", concept, amount)):
                put(tb.cell(i, j), tx, LIGHT if t.get("on_dark") else CAPG, fill=t["panel"] if not t.get("on_dark") else "#24305E",
                    align="r" if j == 2 else "l")
        else:
            hi = kind == "total_hi"
            for j, tx in enumerate(("", concept, amount)):
                put(tb.cell(i, j), tx, "#FFFFFF", fill=(MIDNIGHT if hi and not t.get("on_dark") else CAPG), align="r" if j == 2 else "l",
                    sz=size + (1 if hi else 0))
    # merge the phase cell over its lines
    i = 1
    while i <= len(rows):
        if rows[i - 1][0] == "line" and rows[i - 1][1]:
            j = i
            while j + 1 <= len(rows) and rows[j][0] == "line" and not rows[j][1]:
                j += 1
            if j > i:
                tb.cell(i, 0).merge(tb.cell(j, 0))
            i = j + 1
        else:
            i += 1
    if notes:
        ny = y + h - notes_h
        c.text(x, ny, w, notes_h, [[(n_, {})] for n_ in notes], size=9.5, color=t["muted"], line_spacing=1.0)


def ring(c, cx, cy, r, share, label_value, size=34, thick=None):
    """Single ring (playbook p.80 'Single pie'): the share in Light Blue, the rest in Turquoise-edged Capgemini Blue
    track, value in the centre."""
    from . import pptx_render as R
    th = thick or r * 0.17
    dark = c.t.get("on_dark")
    R._ring(c, cx, cy, r, r - th, 0, 359.9, "#0D69BF" if dark else CAPG, "ring base")
    if share > 0:
        R._ring(c, cx, cy, r, r - th, 0, 360 * share - (0.1 if share >= 1 else 0), LIGHT, "ring value")
    c.text(cx - r, cy - 0.4, 2 * r, 0.8, label_value, size=size, color=c.t["title"] if dark else G8, font=c.t["font_title"], align="c", anchor="m")

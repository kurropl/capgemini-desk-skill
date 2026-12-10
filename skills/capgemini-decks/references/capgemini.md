# Capgemini style (Visual Identity Playbook 2026)

Use for any Capgemini presentation, proposal or offer. Set `meta.theme` to `capgemini` (white background, light sidebar) or `capgemini-dark` (Midnight Blue sidebar with white text and a Light Blue big number). Both set `font_pair` to `ubuntu-sans`. Source: `Capgemini_Visual_Identity_Playbook-2026.pdf`.

## Palette (hex)
| Role | Color |
|---|---|
| Midnight Blue (G8/B13) | `#121A38` |
| Capgemini Blue (B10) | `#0058AB` |
| Light Blue (B6) | `#1DB8F2` |
| Greyscale G9 to G0 | `#090B1B` `#121A38` `#202846` `#4B5972` `#707C8F` `#ADB8C2` `#CAD1D8` `#E4E8EC` `#F3F4F7` `#FFFFFF` |
| Blue ramp B14 to B1 (charts and illustrations only) | `#090B1B` `#121A38` `#042E76` `#063F98` `#0058AB` `#0D69BF` `#1685DA` `#029CE8` `#1DB8F2` `#50C4F2` `#75CDF0` `#A3DEF5` `#C5ECFC` `#E2F6FD` |
| Secondary (small areas, chart categories; never backgrounds) | Blue 8 `#1289E4`, Turquoise `#00D5D0`, Lime `#8BEE9D`, Canary `#FBDD84`, Tangerine `#F8B492` |
| Semantic | Positive `#01937B`, Negative `#E51027` (only for good/bad meaning) |

The three blues are about 90% of all color. In a chart, one highlight in Capgemini Blue, the rest in greyscale (G3) or ramp steps in order, light to dark. Use secondary colors only to tell categories apart.

## Themes
- Light (default): white background, Capgemini Blue text and headings, Light Blue accents, greyscale for the rest.
- Dark: Midnight Blue background, G1 text, Light Blue accents.
- Gradient backgrounds exist (Midnight to Capgemini to Light Blue); the renderer does not draw them, so add one on the cover by hand if wanted. Text goes on the dark end only, and never on Light Blue.

## Typography
- Ubuntu Sans only (free on Google Fonts; install it, otherwise PowerPoint substitutes). Light is the primary weight, Regular for body and small text, ExtraLight only for very large type, Thin only for large numerals in data compositions. No other weights.
- Never all caps in headlines; all caps only for small category labels. Do not stagger titles, and keep contrast at AA or better.

## Do not
- Use textures, Light Blue or any secondary color as a background.
- Put text over a gradient's light area.
- Recolor or invent the logo, or put a partner logo in color over a gradient. Leave a placeholder for the logo and use the official asset.
- Add colors outside this palette or break the color order of a ramp.

## Object library (`scripts/renderer/capgemini.py`)
Brand objects drawn as native, editable shapes; the capgemini themes use them automatically.

| Object | Where it appears | Source in the playbook |
|---|---|---|
| Cover on a smooth dawn gradient mesh, 54-64 pt Light white title, Light Blue subtitle, prompt label, footer line, logo | Cover slide | p.16, p.35, p.57 |
| Section divider: full-bleed deep mesh, giant ghost numeral, white title, Light Blue claim, tracker | Section divider | p.35, p.64 |
| Progress bar, gradient A, bottom aligned, fills with the page number | Every content slide | p.60-61 |
| Ring with the value in the centre | `donut` body | p.80 single pie |
| Stepped bars in the blue ramp | `steps` body | p.80 simple bars |
| Bubbles in Capgemini Blue, Light Blue and Turquoise | `dots` body | p.80 3 dots |
| Multiple figures, huge Light numerals | `figures` body | p.80 multiple figures |
| Gradient header band behind tracker and title (title white), automatic on white slides | Every light content slide | p.35, p.60 |
| Table: Midnight header with white text, zebra rows in G1, Capgemini Blue row labels, Light Blue rule | Standard `table` body (all table types) | p.80 |
| Rectangular cards: gradient bar, big figure or number, title, text; one card can be `featured` (brand gradient fill) | `cards` body (archetype `cg-cards`) | p.35, p.80 |
| Gantt (month chevrons, group and task bars, milestone diamonds) | `gantt` body (`cg-gantt`) | p.60 |
| Governance tiers (gradient block + forum + cadence) | `tiers` body (`cg-tiers`) | p.60 |
| Pricing table (merged phase cells, subtotals, total, notes) | `pricing` body (`cg-pricing`) | p.80 |
| Closing slide on gradient D (`capgemini.closing`, call it by hand) | Optional | p.80 |

- Logo: set `meta.logo_path` to the official white PNG and the cover places it bottom right. Nothing draws or imitates the logo.
- No bold anywhere on these themes (the playbook allows only Regular, Light, ExtraLight and Thin): hierarchy comes from size and color.
- Example: `examples/capgemini-objects.json`.
- To add an object: write a function in `capgemini.py` that takes `(c, spec, slide, body, box)`, register its kind in `content()` in `pptx_render.py`, then add a `body_<kind>` definition and an archetype to `storyline.schema.json`.

## Visual layer: full-bleed gradients, brand mark and image panels
On by default for the capgemini themes; `meta.visual = "clean"` keeps slides white. Direction: scale and contrast, never pixel textures (see `design-direction.md`). Backgrounds are smooth gradient meshes in the brand blues generated with Pillow (soft glows plus fine grain so they do not band on projectors).

**Automatic rhythm** (slides with no `visual`):
- Executive summary, end page, `cg-figures` and `cg-dots`: dark mesh ("night"), Light Blue accents, sidebar drawn open (rule + text, no box).
- `statement`: deeper blue mesh ("deep").
- Everything else: white with a gradient header band behind the title (`visual.band: false` removes it; then a short brand mark sits on the top edge).
- Cover and section divider have their own full-bleed design. The gradient progress bar closes every slide.

**Per slide**, add a `visual` object:
```json
"visual": {
  "background": "light | tint | dark | gradient",
  "band": true,
  "mark": false,
  "image": {"src": "generated:night | generated:deep | generated:dawn | C:/path/photo.jpg",
            "width": 4.2, "caption": "short label", "treatment": "gradient | blue | none"}
}
```
- `image` is a full-bleed panel on the right edge, full height; the content narrows to make room. Use `layout.variant: "full"` (the checker fails an image next to a takeaway sidebar).
- A photo is cropped to the panel. `treatment`: `gradient` (default) fades the foot to Midnight Blue so the caption reads; `blue` makes a duotone through the brand gradient; `none` leaves it. Use real photographs of people and places; fully AI-generated photos are not permitted by the playbook.
- Dark slides swap the tokens: title white, text G1, accents Light Blue.

**When to vary it**: dark for the one or two slides that must land (numbers, the ask), a panel on slides that explain a change, white for dense evidence. At most a third of the deck on dark.

Code: `scripts/renderer/visuals.py`. Example: `examples/capgemini-oferta-ejemplo.json`.

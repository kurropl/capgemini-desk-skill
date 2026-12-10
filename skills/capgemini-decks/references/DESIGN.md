# DESIGN.md: Capgemini deck system

Plain-text design system for AI agents (the format popularised by the awesome-design-md project). Source: Capgemini Visual Identity Playbook 2026, internal use. Content below is our own summary; the playbook is the authority.

## 1. Atmosphere
Confident, technical, human. Deep Midnight Blue and white with a glow of Light Blue. Generous space, very large Light-weight type, one hero per slide. Calm, never loud.

## 2. Color
| Role | Name | Hex |
|---|---|---|
| Primary text / dark background | Midnight Blue | #121A38 |
| Brand / titles on white | Capgemini Blue | #0058AB |
| Accent, numerals on dark | Light Blue | #1DB8F2 |
| Chart secondary | Turquoise | #00D5D0 |
| Greys (used) | #FFFFFF, G1 #F3F4F7, G2 #E4E8EC, G3 #CAD1D8, #707C8F, #4B5972 (G6 in code) |
| Positive / negative | #01937B / #E51027 (status only) |
| Dark surface | #1B2650 panels, #3A476B rules |

Rules: Midnight + Capgemini Blue + Light Blue ≈ 90% of the surface. Secondary colors only inside charts. Never a secondary color as a background.

## 3. Gradients
- A (contrast): Midnight → Capgemini Blue (40%) → Light Blue (70%) → Turquoise; progress bar and brand mark.
- B (common): Midnight → Capgemini Blue → Light Blue.
- C (dark): Midnight (to 45%) → Capgemini Blue.
- D (bright): Capgemini Blue → Light Blue.
In our decks backgrounds are smooth meshes: night (Midnight with a Light Blue glow bottom right), deep (Midnight → Capgemini Blue), dawn (cover).

## 4. Typography
Ubuntu Sans only: Regular, Light, ExtraLight, Thin. Never bold, never all-caps headlines (the prompt label is the one all-caps element).
| Use | Size |
|---|---|
| Cover title | 46–64 pt Light, white |
| Section title | 44–54 pt Light |
| Slide title | 24–28 pt, Capgemini Blue on white, white on dark |
| Hero numeral | 66–330 pt Light |
| Body | 12–16 pt Regular |
| Source / footnote | 9–10 pt |

## 5. Components
- **Cursor**: filled rectangle, ratio 1 : 1.83, Light Blue. **Prompt**: cursor + ALL CAPS label.
- **Progress bar**: gradient A, bottom edge, length = progress through the deck.
- **Brand mark**: 0.9 in gradient A bar at the top edge of white slides.
- **Image panel**: full-bleed right edge, 4.2 in wide, caption as prompt.
- **Charts**: blue ramp for ordered data (#A3DEF5 → #0058AB), Turquoise as the last series.

## 6. Layout
13.33 × 7.5 in, 0.6 in margins, left-aligned text, one hero per slide, content narrows when an image panel is present.

## 7. Do / Don't
Do: scale, space, real photos, one idea. Don't: bold, pixel textures, emoji, stock abstract art, AI-generated photos, boxes inside boxes, recreating the logo (use `meta.logo_path`).

## 8. Agent prompt
"Build the slide as a Capgemini deck: Ubuntu Sans Light, Midnight/Capgemini/Light Blue, one hero element at least 3× larger than the rest, left-aligned, no bold, smooth gradient only."

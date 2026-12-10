# Design direction: impact without decoration

Read this for every Capgemini deck, after `capgemini.md`. It sets how slides should *feel*. The brand rules (colors, type, objects) stay in `capgemini.md`; the playbook always wins over this file.

Written from the principles of three open-source projects, restated in our own words (see `NOTICE`): taste-skill (anti-generic design rules), awesome-design-md (a design system as one plain-text file, here `DESIGN.md`) and UI UX Pro Max (reasoning about audience, emotion and hierarchy before choosing a look).

## The test
A slide has impact when a person across the room can say what it is about in three seconds, and when it could not have been made by pasting content into a template. If the slide looks like "title + three boxes with icons", redo it.

## Rules

1. **One idea, one visual hero.** Every slide has one thing that dominates (a number, a diagram, a sentence, a panel) at least three times larger than anything else. Everything else steps back.
2. **Scale is the decoration.** Use size, not ornament: 60–200 pt numerals, 44–64 pt Light titles on cover and dividers. Do not add shapes to fill space; leave the space.
3. **Contrast of weight, not of boldness.** The brand forbids bold. Get hierarchy from size, from color (Capgemini Blue / Light Blue against Midnight) and from Light vs Regular.
4. **Smooth gradients only.** Backgrounds are gradient meshes in the brand blues with fine grain. No pixel textures, no noise patterns, no stock abstract art, no emoji, no clip-art icons.
5. **No boxes inside boxes.** A card on a card, or a sidebar panel on a gradient, reads as a template. On dark slides the sidebar is an open column (rule + text); on white slides use at most one panel per slide.
6. **Asymmetry over symmetry.** Left-aligned text, content weighted to one side, a panel bleeding off the right edge. Avoid the centered title with three equal columns beneath it.
7. **Rhythm.** Alternate: white evidence slides, dark "landing" slides, an occasional image panel. Never four dark slides in a row; at most a third of the deck dark. The checker warns (DS-01..DS-04).
8. **Restraint with color.** Midnight, Capgemini Blue and Light Blue carry ~90%. Turquoise and the rest only inside charts. Never a secondary color as a background.
9. **Words are part of the design.** Titles are full sentences with the conclusion (≤ ~130 characters). Cut every second adjective. Numbers get units and a period. No "Leveraging synergies".
10. **Real over generic.** Prefer a real client photo, a real figure, a real quote. If there is none, use the gradient mesh and let the typography work; do not use AI-generated photos (playbook rule).

## Dials (decide once per deck, write it down in the storyline notes)

| Dial | Low | High | Default for a GTM offer |
|---|---|---|---|
| Density | one message, few words | dense evidence page | low on landing slides, medium on evidence |
| Drama | mostly white, calm | dark, big numerals, panels | medium: dark on 2 of every 6 slides |
| Imagery | none (typography only) | photo panels | 2–3 panels, only where the slide explains a change |

## Slide patterns that land

- **The number slide** (`cg-figures`): 1–3 numerals at 66+ pt on dark, caption left. Nothing else.
- **The shift slide** (`from-to` + image panel `width 4`): left table, right panel with a 3–5 word caption.
- **The statement slide** (`statement`): one sentence on the deep mesh, ≤ 20 words.
- **The evidence slide** (white): chart or table, one conclusion device, source line.
- **The opener / divider**: giant ghost numeral, white Light title, Light Blue claim.

## Before you render
1. Could any slide be replaced by its title? Then it is a statement slide.
2. Is there a hero on every slide? Is it ≥ 3× the next element?
3. Count dark slides and image panels (limits in rule 7).
4. Are there boxes inside boxes, bold text, emoji, or more than three colors outside charts?
5. Run `check.py`; fix every DS warning or say why not.

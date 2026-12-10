# GTM playbook: decks that sell

For the Go-To-Market team: offers, proposals, pitches, case studies and account plans. Read it before Checkpoint 1 when the deck is for a client or an opportunity. Structure and copy ideas are adapted from the "slides" reasoning of UI UX Pro Max (audience, emotion arc, copy formulas), restated here.

## 1. Pick the deck type (ask once, as multiple choice)

| Type | Audience | Goal | Length | Emotion arc |
|---|---|---|---|---|
| **Offer / proposal** | Client decision makers | Get approval to start | 8–14 | Recognition → tension → relief → confidence → action |
| **Sales pitch / first meeting** | New contact | Earn a second meeting | 6–10 | Curiosity → insight → credibility → invitation |
| **Case study / credential** | Prospects, RFP | Prove we have done it | 5–8 | Situation → stakes → result → "you could be next" |
| **Account plan / QBR** | Internal or client sponsor | Align on growth | 10–16 | Where we are → where the value is → the plan → the asks |
| **Competitive / win-theme** | Internal pursuit team | Decide how to win | 6–10 | Landscape → their strengths → our edge → plan |

## 2. Offer skeleton (default)

1. Cover: the promise in the title ("Una cadena de suministro que anticipa"), client and date.
2. Executive summary: three claims, each backed by a later slide.
3. **Their problem in their numbers** (`donut`, `column`, or `cg-figures`): the cost of staying the same.
4. **The shift** (`from-to`, optional image panel): from how they operate to how they could.
5. **The solution in phases** (`cg-steps` or `timeline`): each step pays for the next.
6. **The investment** (`cg-dots`): where the money goes.
7. **The business case** (`cg-figures`, dark): saving, investment, payback. Nothing else.
8. **Why us / proof** (one case, one number, one quote), then **next steps** with owner and date.

Keep to the storyline rules in `principles.md`: one governing thought, titles that state the conclusion, every number sourced or marked illustrative.

## 3. Copy formulas

- **Title** = subject + verb + result + how much: "El ahorro crece en cada fase y llega a 12 M€ al año".
- **Problem-Agitate-Solve** for slides 3–5: name it, price it, fix it.
- **Before → After → Bridge** for the shift slide.
- **Proof triplet**: client, what we did, the measurable outcome.
- **The ask**: one sentence, one owner, one date. Never "let's connect".
- Cut: "innovative", "end-to-end", "leverage", "best-in-class", "journey" (unless it is literally a journey map).

## 4. Rules the team must not break

- Never invent a client name, number, logo or quote. Unknown data becomes a placeholder; sample decks say "ilustrativo".
- Client names and figures come from the user's files only. Do not paste confidential material into prompts you would not share outside Capgemini.
- Use only the official white logo via `meta.logo_path`; never redraw it.
- No AI-generated photos (playbook). Use real project photos or the gradient panel.
- Language: write the deck in the client's language; set `meta.language` accordingly.
- Dark slides at most a third of the deck; panels on two or three slides.

## 5. Final checklist before sending
- [ ] `check.py` passes with 0 fail, DS warnings reviewed.
- [ ] The exec summary can be read alone and tells the whole story.
- [ ] Every number in the deck is in the sources workbook.
- [ ] The cover and last slide carry no placeholder text.
- [ ] Opened in PowerPoint: Ubuntu Sans installed (or the fallback is acceptable), nothing overflows.

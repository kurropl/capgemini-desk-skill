# Technical-economic offer (oferta técnica y económica)

Use this structure whenever the deliverable is a full Capgemini offer for a project (migration, implementation, managed service): the formal document a client evaluates and signs. It is distilled from a real 200-slide S/4HANA RISE conversion offer. Nothing of that client is reproduced here; only the anatomy.

Start from `examples/capgemini-oferta-tecnica.json` (fictional client, 24 slides, passes the checker) and replace its content. Generate the skeleton with the sections below, then deepen each section as far as the user's material supports (a real offer runs 60-200 slides; the sample is the minimum spine).

## The ten sections

| # | Section | Purpose | Typical slides | Use |
|---|---|---|---|---|
| 0 | Cover + contents | Title, document type, version, date, client + Capgemini logos; numbered contents with page numbers | 2 | `cover`, `agenda-tracker` / `exec-summary` |
| 1 | Introduction and understanding | Show we understood the client's situation, strategy, risks and constraints. Name the chosen approach and why | 4-6 | `cg-cards` (context / approach / result), `statement`, `from-to`, risk table |
| 2 | Project objectives | The partial objectives the project must reach | 1-2 | `process-flow` with a goal under each step |
| 3 | Project approach | The global approach in phases (preliminary, execution, evolution) and the key elements that make it safe (cycles, environments, dual maintenance...) | 5-20 | `timeline-roadmap`, `process-flow`, `cg-steps`, diagrams |
| 4 | Scope | What is done, activity by activity: objective, how, tools, deliverables, assumptions and a RACI. Preliminary activities, the core conversion/implementation, functional adaptations, custom code, integrations, authorizations, testing strategy, training, post go-live support | 20-100 | `comparison-table`, `data-table`, `process-flow`, `cg-cards`, RACI as a `table` |
| 5 | Automation / quality / tooling | Optional strategy sections (test automation, ALM, change management) | 3-15 | `process-flow`, `table` |
| 6 | Methodology | The delivery method, phases, deliverables per phase, specific methods for special activities | 3-6 | `process-flow`, `table` |
| 7 | Organization, team, planning and KPIs | Team roles with minimum experience, dedication of each side, governance in levels, the master plan, KPIs of success | 10-25 | `table` (team), `cg-tiers` (governance), `cg-gantt` (plans), `table` with points (KPIs) |
| 8 | Optional value initiatives | Extras the client may add, each as a one-pager with value, scope and effort | 3-8 | `initiative-one-pager`, `cg-cards` |
| 9 | Capabilities and references | Why Capgemini: numbers, analyst recognition, certifications, 2-5 case studies (challenge, solution, results; technologies, dates, team) | 6-12 | `cg-figures` (dark), `case-example`, `cg-cards` |
| 10 | Economic offer | Price by phase and concept, subtotals, total, discount, payment/billing plan, scenarios (standard vs alternative), bonus-penalty scheme tied to KPIs | 5-8 | `cg-pricing`, `table`, `cg-dots` |
| 11 | Contractual conditions | Terms: collaboration, professional warranty, IP, liability, confidentiality, security, termination | 8-12 | `bullet-argument` (dense text slides are acceptable here) |
| - | Closing | Final slide | 1 | `end-page` |

## Conventions seen in real offers
- **Header**: section number and name as a small kicker above a full-sentence title. Our themes already draw the section tracker plus title on the gradient band.
- **Co-branding**: client logo top right on every slide and on the cover. Set `meta.client_logo_path`; the Capgemini logo comes from `meta.logo_path` (official white PNG). Never redraw logos.
- **Footer**: "Company Confidential © Capgemini <year>" and "Client - date - project | page". Set `meta.footer` for the right-hand text; keep `meta.confidentiality` for the cover line.
- **Document control** on the cover: document type, version ("6.0 Final") and date.
- **Section opener** for each of the main sections: number, name and one-sentence promise (`section_divider`).
- **Every number traced**: prices, KPI weights, durations are data points, so they land in the sources workbook (the checker enforces it).
- **Scenarios**: when the offer has two economic scenarios (for example with and without an optimisation), give each its own `cg-pricing` slide and one slide that compares them.
- **Bonus/penalty scheme**: a KPI table (weight and thresholds) followed by a small table "satisfaction grade -> penalty/bonus".
- **Assumptions and RACI** close each large scope block (tables).

## Building it
1. Ask (multiple choice): scope (full spine or selected sections), economic scenarios (one or two), whether the client logo is available, language.
2. Draft the section list first; every section gets a divider and an executive-summary line (`exec_summary.supports`).
3. Fill the spine slide by slide; use the objects above before writing custom shapes.
4. Run `check.py`, render, open in PowerPoint, review the dark/white rhythm (`design-direction.md`).

Prices and capacities are the user's to provide. Never invent a price, a team size or a reference; use a placeholder and the "ilustrativo" label in samples.

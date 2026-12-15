# Scoring rules and worked examples (Muhammad)

Classroom demonstration — not an eligibility decision. Weights are invented demo values, not immigration rules. Status: **draft for team review** (source: Relocation_Project_Starting_Base.md §3).

## Rules
- Reviewer gives three ratings from 0–5 (rubric in the project base: education 0–5 by qualification, experience = completed years capped at 5, language 0–5 by level).
- Each destination row has whole-number weights 0–100 for education, experience and language; the row must add up to **100**. The server rejects blank, negative, decimal, over-100 and wrong-total values.
- Score = (education ÷ 5 × education weight) + (experience ÷ 5 × experience weight) + (language ÷ 5 × language weight), rounded to one decimal. **Maximum score = 100.**
- Rank highest first. **Ties are broken by destination name (A→Z).** The report shows the first three. If fewer than three distinct destinations are configured, release is blocked.

## Demo weights (Education / Experience / Language)
Canada 40/30/30 · Australia 30/40/30 · Germany 40/40/20 · New Zealand 30/30/40

## Examples (ratings are education, experience, language)
**EX-1 (4, 3, 5)** — given example
| Destination | Education | Experience | Language | Total |
|---|---|---|---|---|
| New Zealand | 24 | 18 | 40 | **82.0** |
| Canada | 32 | 18 | 30 | **80.0** |
| Australia | 24 | 24 | 30 | **78.0** |
| Germany | 32 | 24 | 20 | **76.0** |

Top three: New Zealand, Canada, Australia.

**EX-2 (2, 2, 5)** — partial tie (Australia = Canada)
| Destination | Education | Experience | Language | Total |
|---|---|---|---|---|
| New Zealand | 12 | 12 | 40 | **64.0** |
| Australia | 12 | 16 | 30 | **58.0** |
| Canada | 16 | 12 | 30 | **58.0** |
| Germany | 16 | 16 | 20 | **52.0** |

Top three: New Zealand, Australia, Canada (tie broken by name; Germany excluded).

**EX-3 (3, 3, 3)** — four-way tie: Canada 24+18+18, Australia 18+24+18, Germany 24+24+12, New Zealand 18+18+24 = **60.0** each. Order by name: Australia, Canada, Germany; New Zealand excluded.

**EX-4 (0, 0, 0)** — minimum: all **0.0**; same name order as EX-3.

**EX-5 (5, 5, 5)** — maximum: all **100.0**; same name order as EX-3.

## Backend comparison
Jawad's `scoring.py` has **not** yet been compared with these values (tasks.md T-17, Not Run).

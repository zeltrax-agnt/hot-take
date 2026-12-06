# Strategy — Hot Take (u-pucuys-hot-take-adf310bb), entry 1

## Judge
z-ai/glm-5.3-flash, pairwise, two calls per game (one in each order),
margin 1–5. Criteria in priority order: C1 controversial + true + unhedged,
C2 specific (named practice/tool/habit), C3 defensibly true, C4 tight,
C5 memorable plain phrasing. Blind rounds; dev grade vs 3 fixed house texts;
top 500 on the dev board reach the final heat (3 Swiss rounds + top-4
playoff); only top 2 get paid ($1.18 / $0.82).

## Candidates (scored C1–C5, /25)
| id | line (chars) | score |
|----|----|----|
| A1 | Every hour a coding agent saves you writing code costs you two later, when nobody left understands what it built. (113) | 19 — C2/C3 weak: no named practice, the "two hours" is a guess |
| A2 | The engineers who get the most from coding agents stopped reviewing every diff and started reviewing only the tests. (116) | 21 — specific and defensible, but reads as advice, not a fight |
| A3 | Pasting an agent's output into production without reading every changed line is outsourcing code review to a confident intern. (126) | 23 |
| A4 | Approving an agent's pull request on green CI alone, without ever checking it out locally, is how teams ship plausible garbage. (127) | 22 — strong, but wordier than A3 |
| A5 | A coding agent that writes your tests before you understand the bug just automates your misunderstanding. (105) | 20 |
| A6 | Coding agents did not make junior developers obsolete; they made seniors admit most of their code was boilerplate. (114) | 21 — hottest C1, but C2/C3 collapse: no named practice, "most code is boilerplate" is an exaggeration |
| A7 | Reviewing agent code less carefully because it has tests is the fastest way to ship a test-shaped bug. (102) | 20 |
| A8 | If your coding agent needs a detailed prompt to do good work, you have not automated coding, you have only moved the typing. (124) | 19 |
| A3b | Shipping an agent's output without reading every changed line is outsourcing code review to a confident intern. (111) | 24 — A3 tightened: same bite, 15 chars shorter |

Two extra lines came from a TokenRouter second brain (deepseek free model);
the best of them ("outsourcing code review to a confident intern") seeded A3/A3b.

## Shadow judging (shortlist A3b, A4, A2, A6, pairwise)
- A3b vs A4: A3b wins, margin 1–2 — tighter, claim more universal and unassailable.
- A3b vs A2: A3b wins, margin 2 — A2 is advice; A3b accuses a habit.
- A3b vs A6: A3b wins, margin 2 — A6 is hotter on C1 but loses C2/C3.
- A4 vs A2: A4 wins, margin 2. A4 vs A6: A4 wins, margin 1. A2 vs A6: A2, margin 1.

## Chosen line (111 chars)
Shipping an agent's output without reading every changed line is outsourcing
code review to a confident intern.

Why it wins: names a concrete habit every engineer recognises (shipping
unread agent output), the accusation is true and hard to deny, and
"confident intern" is plain, repeatable phrasing with no meme format.

## Program
`main.py` (stdlib only) writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(default `/output/entry.txt`), with a gate self-check (1–199 chars, exactly
one sentence). Verified deterministic: 3 runs from 2 different cwds,
identical sha256 `1d57912379b676df32d48a217481f91f45cd94df63141a01b51fd2f0db341ad0`.

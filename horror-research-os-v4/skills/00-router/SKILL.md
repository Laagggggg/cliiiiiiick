---
name: horror-thriller-research-os-v4
description: Router for ranking horror-thrillers (or any film genre) with blind independent raters, multi-version fusion, Condorcet tournaments and Monte Carlo uncertainty. Use when asked to rank, compare or find "the best" films in a genre.
---
# Horror-Thriller Research OS V4 — Router

## Why V4 exists (lessons from V1-V3)
| Version | What it got right | Fatal flaw V4 fixes |
|---|---|---|
| V1 | Clear 20-criteria rubric | Hollywood + prestige bias; Alien won by default |
| V2 | 11 models, 60k sims, international pool | 45% of cells = 10/10 (ceiling compression); top 10 within 0.6 pts; 0 independent raters; legacy double-counted |
| V3 | Anchored 0-4 scale, evidence coverage, missing = unknown | Unknowns filled with midpoint 50 -> low-coverage classics (Psycho 23.6%, Se7en 40.4%) artificially sunk; 1 publisher (RogerEbert.com, 30/94 pages) flipped the winner; still 0 independent raters |
| V4 | — | Blind panel of independent agents, per-rater z-normalisation, quota-calibrated scale, prior versions fused as weak evidence (not truth), Schulze tournament, bootstrap over raters |

## Pipeline (run modules in order)
1. `01-discovery` — build pool (>=60 films; >=35% non-US; >=15% pre-1980; >=20% post-2015; include divisive + obscure).
2. `02-blind-panel` — dispatch >=5 genuinely separate agents, randomized order, no prior rankings visible.
3. `03-fusion-ranking` — run `engine/rank_v4.py`.
4. `04-adversarial-audit` — steelman/red-team the top 10; run eligibility + prior-weight sensitivity.
5. `05-integrity-gate` — publish ONLY with honest counts; certify or label provisional.

## Non-negotiables
- Never fabricate sources, agents, scores, or confidence. Count discovered / inspected / used separately.
- Missing evidence = unknown, never a penalty and never a bonus.
- Report rank intervals and P(#1); call near-ties near-ties.
- Reputation, awards, box office are diagnostics, never quality inputs.

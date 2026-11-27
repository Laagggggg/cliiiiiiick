# Horror-Thriller Research OS V5 — Results

**Evidence:** 707 distinct URLs (626 film-specific source rows + 96 human-ratings URLs, some overlap) · 10 methodology raters · real human ratings for 36 films (TSZDT 2026 poll rank, IMDb rating, RT critics/audience scores) · V4 prior · 20,000 Monte Carlo sims · seed 20261127

## Honest framing
- **The 10 raters are AI agents, not humans.** Each uses a genuinely different method, listed below. Real human judgment comes in through the human-ratings layer (IMDb voters, RT critics, the 4,000+ lists aggregated by the TSZDT poll).
- **Every source is a search-result snippet (verified=snippet).** WebFetch was blocked for most hosts, so 0 pages were read in full. Stances can be wrong where a snippet misleads.
- TSZDT ranks partly come from a Letterboxd mirror of the 2026 list. Some RT/IMDb values came from third-party mirrors. All are noted per row in `data/human_signals.csv`.

## Fusion
Score = weighted z-average over the layers a film has (missing = unknown, not penalized):
- 45% methodology panel
- 30% human ratings
- 10% source tone (Beta-shrunk toward the pool's positive share, k = 12)
- 15% V4 prior

Uncertainty comes from 20,000 simulations that randomize:
- layer weights (Dirichlet)
- which raters are included (bootstrap)
- which sources are included (bootstrap)
- which human metrics are included (30% random dropout each)

## The 10 methodologies
| # | Method | Its #1 |
|---|---|---|
| r1 | Pairwise round-robin (630 decisions) | Alien (35-0) |
| r2 | Neoformalist / Bordwell style analysis | Psycho |
| r3 | Hitchcockian suspense theory | Jaws |
| r4 | Affective fear psychology (Carroll + recreational fear) | The Exorcist |
| r5 | Screenplay setup/payoff audit | Alien |
| r6 | Cultural/thematic (Wood, Clover, Creed) | Get Out |
| r7 | Modern general-audience "Friday night test" | The Thing |
| r8 | Contrarian anti-canon audit | The Thing |
| r9 | Global/comparative cinema | Cure |
| r10 | Time-indexed: 0.7 × how it plays now + 0.3 × achievement at release | Alien |

Agreement: Kendall W = 0.29 and mean pairwise Spearman = 0.21 (minimum −0.35). V4's panel had W = 0.92, so these raters are about 3× more diverse. Seven different films got first-place votes.

## Top 10
| # | Film | Score | P(#1) | P(top10) | 90% CI | Panel | Human | Source tone | V4 | Panel avg rank |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | **Alien** (1979) | 70.8 | **94.6%** | 100% | 1–2 | 1 | 2 | 4 | 2 | 4.1 |
| 2 | **The Thing** (1982) | 66.5 | 3.2% | 99.7% | 2–4 | 2 | 8 | 2 | 1 | 7.9 |
| 3 | **Psycho** (1960) | 63.3 | 1.7% | 99.9% | 2–5 | 3 | 1 | 20 | 5 | 10.6 |
| 4 | **Jaws** (1975) | 62.7 | 0.2% | 99.6% | 2–7 | 4 | 4 | 10 | 3 | 12.4 |
| 5 | **Rosemary's Baby** (1968) | 56.1 | 0% | 83.7% | 5–13 | 8 | 6 | 32 | 9 | 13.0 |
| 6 | **The Innocents** (1961) | 56.1 | 0% | 71.4% | 5–15 | 17 | 9 | 8 | 4 | 17.0 |
| 7 | **The Vanishing** (1988) | 55.7 | 0% | 60.4% | 5–16 | 13 | 17 | 6 | 7 | 15.8 |
| 8 | **The Shining** (1980) | 54.7 | 0% | 62.2% | 4–21 | 5 | 7 | 36 | 11 | 12.4 |
| 9 | **The Silence of the Lambs** (1991) | 54.6 | 0% | 54.2% | 5–19 | 18 | 3 | 29 | 10 | 17.1 |
| 10 | **The Exorcist** (1973) | 54.1 | 0.2% | 51.9% | 3–26 | 7 | 12 | 33 | 12 | 13.8 |
| 11–20 | The Wailing · Texas Chain Saw Massacre · Halloween · Se7en · Cure · Ringu · Don't Look Now · Les Diaboliques · Hereditary · Misery |||||||||||

Places 5–13 overlap heavily: they are a pack, not a ladder. Removing any single layer keeps Alien #1 and the same top 4.

## Methodology head-to-head (out of 10 raters)
Alien beats every other top-10 film: The Thing 8-2, Psycho 7-3, Jaws 9-1, The Shining 7-3, The Innocents 10-0, Silence 10-0.
The Thing beats everyone except Alien. Psycho vs Jaws is 5-5. Jaws vs The Exorcist is 5-5. Rosemary's Baby vs Silence is 5-5.

## Why V5 flipped #1 from The Thing (V4) to Alien
1. **Different methods converge on Alien.** V4's 5 same-method raters preferred The Thing 7-2. V5's 10 different methods prefer Alien 8-2. Alien never ranks below #7 except under global-cinema (#13). The Thing falls to #11–18 under neoformalist, fear-psychology, cultural and global methods.
2. **Real human data favors Alien.** It has the higher IMDb (8.5 vs 8.2), RT critics (93 vs 85) and RT audience (94 vs 92). The Thing leads only in the TSZDT poll (6 vs 7).
3. **Conclusion across versions:** Alien and The Thing are co-favourites. V5 is the stronger evidence base, so Alien takes #1.

# Horror-Thriller Research OS V4 — Results

**Run:** 2026-11-27 · 5 blind independent rater agents · 68 films · 2,720 panel cells · 12-layer fusion engine · 20,000 Monte Carlo trials per gate · seed 20261127

## Verdict
**#1 The Thing (1982).** It wins under both genre gates, all 7 preference profiles, decorrelated weights, panel-only (no prior versions), Schulze, and minimax regret. It finished first in 68–69% of simulations and its 90% rank interval is 1–3.
Certification under `05-integrity-gate`: **"leading but contested"**, not "robust." It passes every numeric test, but all five raters share one base model, so their agreement (W = 0.92) overstates how independent they are.

## Main ranking — open gate (horror + thriller ≥ 11, both ≥ 4)
| # | Film | Score | P(#1) | P(top10) | 90% rank CI |
|---|---|---|---|---|---|
| 1 | The Thing (1982) | 81.7 | 68.4% | 100% | 1–3 |
| 2 | Alien (1979) | 79.4 | 15.2% | 100% | 1–4 |
| 3 | Jaws (1975) | 78.9 | 15.1% | 99.9% | 1–5 |
| 4 | The Innocents (1961) | 74.5 | 1.1% | 99.5% | 2–8 |
| 5 | Psycho (1960) | 72.2 | 0.0% | 94.7% | 4–11 |
| 6 | The Wailing (2016) | 71.4 | 0.05% | 84.0% | 4–14 |
| 7 | The Vanishing (1988) | 70.7 | 0.02% | 81.8% | 4–14 |
| 8 | Hereditary (2018) | 68.8 | 0.02% | 63.1% | 5–15 |
| 9 | Rosemary's Baby (1968) | 67.9 | 0% | 44.0% | 7–15 |
| 10 | The Silence of the Lambs (1991) | 67.7 | 0.02% | 46.0% | 5–17 |
| 11–20 | The Shining 67.5 · The Exorcist 67.2 · Cure 67.1 · Se7en 66.7 · Don't Look Now 66.6 · The Descent 63.6 · Texas Chain Saw 61.1 · Les Diaboliques 58.8 · Body Snatchers '78 57.2 · Get Out 56.5 |||||
| 21–30 | Ringu · Under the Shadow · Halloween · The Orphanage · Misery · The Others · Audition · REC · Repulsion · Green Room |||||

Scale: 50 + 15·z, so 50 is the average film in an already elite pool. Places 8–15 are a statistical pack, with overlapping intervals.

## Strict gate (horror ≥ 5.5 AND thriller ≥ 5.5)
The Thing · Alien · Jaws · Psycho · The Wailing · Rosemary's Baby · Cure · Don't Look Now · The Descent · Texas Chain Saw Massacre.
The strict gate cuts films that are mostly one genre: The Vanishing and Silence/Se7en (thriller-heavy, H ≈ 4.3), and Hereditary, The Exorcist and The Innocents (horror-heavy, T ≈ 4.5–4.9). The top 3 is identical for every gate value from 4.5 to 6.0.

## Purpose rankings (open gate)
- **Max horror:** The Thing · Alien · Texas Chain Saw · Jaws · Hereditary · The Wailing
- **Psychological mystery:** The Thing · The Vanishing · Jaws · The Innocents · Alien · The Wailing
- **Adrenaline:** The Thing · Alien · Jaws · Psycho · The Descent
- **2000+:** The Wailing · Hereditary · The Descent · Get Out · Under the Shadow · The Orphanage
- **2020+:** Weapons · The Invisible Man · Bring Her Back · When Evil Lurks · Speak No Evil. All score below the pool average; see bias B3.
- **Non-US:** The Innocents · The Wailing · The Vanishing · Cure · Don't Look Now
- **Overlooked (absent from every V1–V3 list):** **The Innocents** (biggest discovery, #4 overall) · Halloween · The Others · Audition

## Head-to-head (voters = 5 raters + prior lists that include both films)
The Thing beats Alien 7–2, Jaws 7–2, The Wailing 6–3, Psycho 7–0 and The Innocents 5–0. Alien vs Jaws is 5–4 (a coin flip). The Wailing beats Alien 5–4 but loses to Jaws 2–7.

## Version reconciliation
| | V2 #1 | V3 #1 | V4 #1 |
|---|---|---|---|
| Winner | Jaws (97.4) | The Vanishing (70.8) | **The Thing (81.7)** |
| Why it changed | — | V3 filled unknowns with a midpoint, which sank low-coverage classics (Psycho at 23.6% coverage) | V4 treats unknowns as unknown, z-normalizes each rater, and gives priors only 25% weight |
The Thing was top 4 in V2, #2 in V3, #1 in the V3 horror-first list, and #1 in V4. It is the only film near the top of every version.
Biggest movers: The Innocents was absent before and is now #4. Get Out falls from #5 (V2) and #3 (V3) to #20, because the blind raters scored its fear (F) low. Se7en lands at #14 and Under the Shadow falls from #4 (V3) to #22.

## Reliability and calibration
- Ceiling: 1.5% of cells are 10/10 and 13.5% are ≥ 9 (V2: 45.3% and 86.0%). Compression is fixed.
- Kendall's W on rater totals = 0.924. ICC(2,k) per domain = 0.96–0.99.
- Correlated domains: D–P 0.81, N–C 0.66, N–D 0.64. The decorrelated-weight model gives the same top 5.
- Pareto front (13 films): no film dominates on every domain.

## Biases still present (be suspicious here)
- **B1 Shared-model agreement.** All 5 raters are the same base model with different lenses. W = 0.92 shows they agree, not that they are independent; they may share training-data canon priors. Real fix: human raters or different model families.
- **B2 Canon gravity.** The panel top 3 is the classic US/UK canon, even with blinding and a world-cinema auditor on the panel. That could be real quality or shared prior.
- **B3 Recency deflation.** Every 2020+ film scores below 50. A base model has less exposure to recent films, so this cannot be separated from real quality yet.
- **B4 Post-hoc rescaling.** All 5 raters rescaled columns to meet quotas. Rank-preserving shifts are neutralized by z-scoring; rounding to half points is not.
- **B5 No sources inspected in this run.** V4 is knowledge-based judgment plus fusion of V2 and V3. It did not inspect 400 sources.
- **B6 Genre gate.** The definition of "horror-thriller" changes places 4–15. The top 3 holds either way.

## What would flip #1
Alien overtakes The Thing if the S (suspense) and A (audiovisual) weights rise together and F stays low, or if human raters disagree with the panel's 7–2 preference. Jaws overtakes if story/character weight dominates: Jaws is #1 under the `story_first` profile.

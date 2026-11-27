---
name: fusion-ranking-engine
description: Twelve-layer quantitative fusion of blind panel scores and prior-version rankings with Schulze, Monte Carlo, Pareto and minimax regret.
---
# Fusion engine (`engine/rank_v4.py`)
L1 ingest panel · L2 per-rater per-domain z-scores (kills leniency bias) · L3 confidence weights · L4 Kendall's W + ICC(2,k) · L5 domain-correlation audit + decorrelated weights · L6 prior lists -> normal-quantile z; V3 entries weighted by their evidence coverage; V2 horror/robustness lists half-weight (derived from same matrix) · L7 fusion = 75% panel + 25% priors (no prior -> panel only, no penalty) · L8 dual-genre gate H>=5.5 & T>=5.5 with 4.5-6.5 sensitivity · L9 Schulze (raters + prior lists as voters) · L10 20k sims: rater bootstrap x Dirichlet weights x prior share U(0,.5) x noise · L11 Pareto front + minimax regret across 7 preference profiles · L12 purpose rankings, controversy SD, V2->V4 rank migration.
Run: `python3 -I engine/rank_v4.py` from the package root. Seed fixed (20261127).
Interpretation: display score = 50 + 15·z (50 = average film in an already elite pool). P(#1) is a model frequency, not an objective probability.

# EXECUTE: Horror-Thriller Research OS V4 → V5

You are the research director. Load `skills/00-router/SKILL.md` and run modules 01→05 in order. The goal is the ranking that survives the strongest criticism, not the most impressive-looking one.

## Hard rules
1. **Independence is real or it is disclosed.** Dispatch ≥5 FRESH agents (not forks) as blind raters, each with its own randomized order. If you can, mix model families or add human raters, because V4's agreement (W = 0.92) came from one shared base model.
2. **Calibration quotas:** per domain, ≤4 tens and ≤14 scores ≥9, with a mean around 7.0–7.5. The engine z-normalizes each rater.
3. **Missing = unknown.** Never fill gaps with a midpoint (V3's error) or a maximum.
4. **Prior versions are evidence, not truth.** Default prior share is 25%, swept from 0 to 50%. V3 entries are weighted by their evidence coverage.
5. **Run both genre gates** (strict and open). Report what each one cuts.
6. **Report uncertainty:** P(#1), P(top10), 90% rank interval, Schulze, minimax regret, Pareto front. Call near-ties near-ties.
7. **Count honestly:** sources discovered, inspected and used; agents actually dispatched; cells scored.

## V5 upgrades (do these next)
- **Evidence layer:** for the top 30, inspect ≥10 sources each (≥3 non-English and ≥3 dissenting reviews), store them in `data/evidence.csv` (film, domain, claim, url, stance), and use them to set per-film rating noise.
- **Recency correction:** add a rater batch restricted to post-2018 films, plus an external audience/critic signal, to test bias B3.
- **Pool expansion:** reach ≥120 films, including Pulse, Noroi, Lake Mungo, The Medium, Incantation, Exhuma, Late Night with the Devil, Oddity, Strange Darling, Cuckoo, Pearl, Smile, Raw, Thirst, Shutter, Dark Water, A Dark Song, Dead Ringers, Peeping Tom, Night of the Demon, Cat People and The Haunting (1963).
- **Human validation:** have ≥3 people rank a 10-film holdout and report Spearman ρ against the engine.

Run: `python3 -I engine/rank_v4.py` and `GATE_MODE=open python3 -I engine/rank_v4.py`

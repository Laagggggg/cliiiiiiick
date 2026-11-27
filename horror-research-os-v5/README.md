# Horror-Thriller Research OS V5
- `RESULTS_V5.md`: top 10, per-layer ranks, head-to-heads, why #1 flipped
- `raters/`: 10 methodology raters (r1-r10 CSVs + method notes), protocol, randomized orders
- `sources/`: 626 film-specific source rows (6 batches) + 96 human-ratings URLs, with stance, language, type, claim
- `data/human_signals.csv`: TSZDT 2026 rank, IMDb, RT critics/audience per film (provenance in notes)
- `engine/rank_v5.py`: 4-layer fusion + 20k Monte Carlo (`python3 -I engine/rank_v5.py`)
- `skills/`: V4 skill library carried forward

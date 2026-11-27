---
name: blind-rater-panel
description: Dispatch independent blind rater agents with a calibrated 8-domain rubric and quotas; the single biggest validity upgrade over persona-simulation.
---
# Blind rater panel
- Use the Agent tool: spawn >=5 FRESH agents (not forks — forks inherit context and are not blind). Background them in parallel.
- Each gets: `panel/RATER_PROTOCOL.md` + its own randomized order file (different seed). Forbid reading other repo files.
- Give each a different vigilance lens (horror psychologist, screenwriter, craft/DP/sound, world-cinema bias auditor, red-team modern viewer) but the SAME rubric, so disagreement is measurable.
- Rubric: S suspense, F fear, N narrative, C human stakes, A audiovisual, D direction, O originality/depth, P persistence (0-10, halves) + diagnostics H horror-share, T thriller-share, confidence 1-3, biggest-weakness note.
- Quotas per domain: <=4 tens, <=14 scores >=9, mean ~6.8-7.6. Agents must self-verify with python.
- Never invent a rater. If fewer agents ran, say so; the engine needs >=2.

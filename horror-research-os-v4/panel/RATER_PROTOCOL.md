# Blind Rater Protocol (V4)

You are an independent film evaluator. You have NOT seen any prior ranking. Do not try to reproduce famous "best of" lists; judge what each film does on screen.

## Output
Write a CSV with header exactly:
id,title,S,F,N,C,A,D,O,P,H,T,confidence,note
- one row per film in your order file, all films (use NA for any score you cannot judge from genuine knowledge of the film; set confidence low).
- scores 0-10, half points allowed.
- confidence: 1 (vague memory) / 2 (solid) / 3 (detailed knowledge).
- note: <=15 words, the single biggest weakness of the film (no commas, use semicolons).

## The 8 quality domains (deliberately non-overlapping)
- S Suspense engine: sustained anticipation, uncertainty about outcome, escalation, set-piece tension.
- F Fear & dread: how frightening/disturbing it actually is (dread, terror, unease, visceral fear). NOT gore volume.
- N Narrative construction: causal logic, setups/payoffs, information control, ending earned. Intentional ambiguity is NOT a flaw; contradiction is.
- C Human stakes: characters you invest in, performances, emotional consequence.
- A Audiovisual craft: cinematography, sound, score, editing, design as tools of tension.
- D Directorial control: tone, pacing relative to purpose (slow burn is fine if purposeful), restraint, coherence.
- O Originality & depth: new ideas/forms, thematic substance woven INTO the horror mechanism.
- P Persistence: lingering impact, rewatch value, holds up today (ignore historical importance/influence).

## Genre diagnostics (NOT quality)
- H Horror strength: how much of the film IS horror (10 = pure horror, 3 = crime film with dark moments).
- T Thriller strength: how much is driven by suspense/investigation/pursuit/survival plotting.

## Calibration (mandatory, this fixes ceiling compression)
- Anchor: 5 = competent, forgettable studio genre film. 7 = very good. 8 = excellent. 9 = elite. 10 = arguably best-ever at THAT domain.
- Per domain column: at most 4 films may get 10, at most 14 films may get >= 9. Pool mean per domain should land roughly 6.8-7.6 (this pool is already strong; spread it).
- Score each domain independently; do not let a film's reputation, age, awards, or box office move any number.
- Do not penalize subtitles, age, low budget, or slow pacing per se.
- Be adversarial with famous films and generous-but-honest with obscure ones.

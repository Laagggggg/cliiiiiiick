# V5 Methodology Rater Protocol

You are one of 10 independent raters. Each rater uses a DIFFERENT evaluation methodology (yours is stated in your instructions). You have not seen any prior ranking; do not try to reproduce famous lists.

Task: rank all 36 films in your order file from 1 (best horror-thriller) to 36, applying YOUR methodology rigorously and showing it worked (your method should produce outcomes another method would not).

Output CSV (write to the given path), header exactly:
id,title,rank,score,reason
- rank: 1..36, each used exactly once.
- score: 0-100 on your method's own scale (spread it: best ~95, worst in this elite pool ~50).
- reason: <= 25 words explaining placement IN TERMS OF YOUR METHOD (no commas; use semicolons).

Also write a short methodology note (<= 150 words) to the given .md path describing exactly how you applied your method.

Rules: judge the film as it plays; reputation/awards/box office are not evidence unless your method explicitly is about legacy. No subtitles/age/budget penalties. Be decisive.

---
name: adversarial-ranking-audit
description: Red-team the top of a film ranking — steelman, weakness transfer, reputation-inflation, eligibility and prior-share sensitivity.
---
# Adversarial audit (for every top-10 film)
1. Strongest case for #1, strongest case against (use panel weakness notes).
2. Which rival beats it on its weakest domain (from raw domain means).
3. Reputation check: compare V2 rank (legacy-weighted) vs V4 panel-only rank; >10-place drop = inflated, >10-place rise = previously underrated.
4. Does it survive: panel-only (0% priors)? decorrelated weights? each purpose profile? gate 4.5-6.5?
5. Controversy: rater SD of totals; high SD = taste-dependent, flag it.
6. Could an overlooked film beat it? Check `overlooked_not_in_any_prior_list`.
7. What evidence would flip it (state concretely).

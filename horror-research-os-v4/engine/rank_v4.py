#!/usr/bin/env python3
"""Horror-Thriller Research OS V4 - consensus fusion engine.

Layers
  L1  Blind panel ingest (5 independent raters, randomized order, no prior rankings shown)
  L2  Rater de-biasing: per-rater, per-domain z-scores (removes leniency / scale use)
  L3  Confidence weighting (rater self-reported knowledge 1-3)
  L4  Reliability: Kendall's W on totals, ICC(2,k) per domain
  L5  Domain correlation audit + decorrelated (effective-weight) model
  L6  Prior-version layer: V2/V3 lists -> normal-quantile scores, V3 shrunk by evidence coverage
  L7  Fusion: panel (default 75%) + prior versions (25%) on a common z scale
  L8  Dual-genre eligibility gate (mean H and T) + sensitivity
  L9  Condorcet / Schulze tournament (raters + prior lists as voters)
  L10 Monte Carlo (rater bootstrap x Dirichlet weights x prior weight x rating noise)
  L11 Pareto front + minimax regret across preference profiles
  L12 Purpose rankings, controversy index, reputation-inflation audit
Usage: python3 -I engine/rank_v4.py   (run from horror-research-os-v4/)
"""
import csv, json, math, os, sys
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOM = ["S", "F", "N", "C", "A", "D", "O", "P"]
W_BASE = dict(S=.22, F=.18, N=.16, A=.12, C=.10, D=.10, O=.07, P=.05)   # V3 budget, carried forward
PROFILES = {
    "balanced":      W_BASE,
    "horror_max":    dict(S=.25, F=.40, N=.05, C=.05, A=.15, D=.05, O=.03, P=.02),
    "psych_mystery": dict(S=.15, F=.20, N=.30, C=.10, A=.05, D=.05, O=.10, P=.05),
    "adrenaline":    dict(S=.45, F=.20, N=.05, C=.10, A=.12, D=.05, O=.01, P=.02),
    "craft":         dict(S=.10, F=.10, N=.10, C=.10, A=.30, D=.25, O=.10, P=.05),
    "story_first":   dict(S=.10, F=.10, N=.30, C=.25, A=.05, D=.05, O=.10, P=.05),
    "equal":         {d: 1/8 for d in DOM},
}
PRIOR_SHARE = 0.25
GATE = 5.5          # mean H and mean T must both reach this for the main ranking
rng = np.random.default_rng(20261127)


def load_films():
    with open(os.path.join(ROOT, "data/films.csv")) as f:
        return {int(r["id"]): r for r in csv.DictReader(f)}


def num(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return np.nan


def load_panel(films):
    ids = sorted(films)
    idx = {i: k for k, i in enumerate(ids)}
    raters = []
    for r in range(1, 10):
        p = os.path.join(ROOT, f"panel/rater{r}.csv")
        if not os.path.exists(p):
            continue
        M = np.full((len(ids), len(DOM) + 3), np.nan)   # 8 domains, H, T, conf
        notes = {}
        with open(p) as f:
            for row in csv.DictReader(f):
                i = int(row["id"])
                if i not in idx:
                    continue
                M[idx[i], :8] = [num(row[d]) for d in DOM]
                M[idx[i], 8] = num(row["H"]); M[idx[i], 9] = num(row["T"])
                M[idx[i], 10] = num(row.get("confidence"))
                notes[i] = row.get("note", "")
        raters.append(dict(name=f"rater{r}", M=M, notes=notes))
    return ids, raters


def zscore_cols(M):
    Z = np.full_like(M, np.nan)
    for j in range(M.shape[1]):
        c = M[:, j]; m = np.nanmean(c); s = np.nanstd(c)
        Z[:, j] = (c - m) / (s if s > 0 else 1)
    return Z


def panel_domain_z(raters, pick=None):
    """confidence-weighted mean of per-rater z-scores -> (n_films, 8)"""
    pick = range(len(raters)) if pick is None else pick
    num_ = 0; den = 0
    for k in pick:
        M = raters[k]["M"]
        Z = zscore_cols(M[:, :8])
        conf = np.nan_to_num(M[:, 10], nan=2.0)[:, None]
        w = np.where(np.isnan(Z), 0, conf)
        num_ = num_ + np.nan_to_num(Z) * w
        den = den + w
    with np.errstate(invalid="ignore", divide="ignore"):
        out = num_ / den
    return out, den


def utility(DZ, w):
    wv = np.array([w[d] for d in DOM]); wv = wv / wv.sum()
    X = np.where(np.isnan(DZ), 0.0, DZ)        # unknown domain -> pool mean, NOT a penalty
    return X @ wv


def kendall_w(R):
    """R: raters x items ranks (complete)."""
    m, n = R.shape
    S = ((R.sum(0) - m * (n + 1) / 2) ** 2).sum()
    return 12 * S / (m ** 2 * (n ** 3 - n))


def icc2k(Y):
    """Y: items x raters, complete. ICC(2,k)."""
    n, k = Y.shape
    gm = Y.mean()
    msr = k * ((Y.mean(1) - gm) ** 2).sum() / (n - 1)
    msc = n * ((Y.mean(0) - gm) ** 2).sum() / (k - 1)
    sse = ((Y - Y.mean(1, keepdims=True) - Y.mean(0, keepdims=True) + gm) ** 2).sum()
    mse = sse / ((n - 1) * (k - 1))
    return (msr - mse) / (msr + (msc - mse) / n)


def inv_norm(p):
    # Acklam rational approximation
    a = [-3.969683028665376e+01, 2.209460984245205e+02, -2.759285104469687e+02, 1.383577518672690e+02, -3.066479806614716e+01, 2.506628277459239e+00]
    b = [-5.447609879822406e+01, 1.615858368580409e+02, -1.556989798598866e+02, 6.680131188771011e+01, -1.328068155288572e+01]
    c = [-7.784894002430293e-03, -3.223964580411365e-01, -2.400758277161838e+00, -2.549671669931185e+00, 4.374664141464968e+00, 2.938163982698783e+00]
    d = [7.784695709041462e-03, 3.224671290700398e-01, 2.445134137142996e+00, 3.754408661907416e+00]
    if p < 0.02425:
        q = math.sqrt(-2 * math.log(p))
        return (((((c[0]*q+c[1])*q+c[2])*q+c[3])*q+c[4])*q+c[5]) / ((((d[0]*q+d[1])*q+d[2])*q+d[3])*q+1)
    if p > 1 - 0.02425:
        return -inv_norm(1 - p)
    q = p - 0.5; r = q * q
    return (((((a[0]*r+a[1])*r+a[2])*r+a[3])*r+a[4])*r+a[5])*q / (((((b[0]*r+b[1])*r+b[2])*r+b[3])*r+b[4])*r+1)


def load_priors(ids):
    """Each list -> z (normal quantile of position within the 68-film pool); absent = unknown."""
    lists = {}
    with open(os.path.join(ROOT, "data/prior_versions.csv")) as f:
        for r in csv.DictReader(f):
            cov = None
            if r["notes"].startswith("cov="):
                cov = float(r["notes"][4:])
            lists.setdefault(r["list"], []).append((int(r["film_id"]), int(r["position"]), cov))
    # reliability of each list as evidence (V2 ceiling-compressed, V3 evidence-thin, robustness duplicates v2)
    LW = dict(v2_balanced=1.0, v2_horror_first=0.5, v2_robustness=0.5, v3_balanced=1.0, v3_horror_first=0.4)
    N = len(ids)
    num_ = np.zeros(N); den = np.zeros(N)
    per_list = {}
    for name, items in lists.items():
        z = np.full(N, np.nan)
        for fid, pos, cov in items:
            z[ids.index(fid)] = inv_norm(1 - (pos - 0.5) / N)
            w = LW[name]
            if name == "v3_balanced":
                w *= cov if cov is not None else 0.5    # V3 midpoint-filled unknowns: trust ~ coverage
            num_[ids.index(fid)] += z[ids.index(fid)] * w
            den[ids.index(fid)] += w
        per_list[name] = z
    with np.errstate(invalid="ignore"):
        prior = num_ / den
    return prior, den, per_list


def schulze(ballots, n):
    """ballots: list of score vectors (nan = no opinion). returns schulze ranking order."""
    d = np.zeros((n, n))
    for b in ballots:
        for i in range(n):
            if np.isnan(b[i]):
                continue
            for j in range(n):
                if i != j and not np.isnan(b[j]) and b[i] > b[j]:
                    d[i, j] += 1
    p = np.where(d > d.T, d, 0)
    for i in range(n):
        for j in range(n):
            if i != j:
                for k in range(n):
                    if k != i and k != j:
                        p[j, k] = max(p[j, k], min(p[j, i], p[i, k]))
    wins = np.array([sum(p[i, j] > p[j, i] for j in range(n) if j != i) for i in range(n)])
    return wins, d


def main():
    films = load_films()
    ids, raters = load_panel(films)
    K = len(raters)
    if K < 2:
        sys.exit("need >=2 rater files in panel/")
    title = lambda i: films[ids[i]]["title"]
    year = lambda i: int(films[ids[i]]["year"])
    N = len(ids)
    out = {"raters": K}

    # ---- L1/L2/L3 panel
    DZ, cover = panel_domain_z(raters)
    raw = np.nanmean(np.stack([r["M"][:, :8] for r in raters]), axis=0)   # mean raw 0-10 per domain
    H = np.nanmean(np.stack([r["M"][:, 8] for r in raters]), 0)
    T = np.nanmean(np.stack([r["M"][:, 9] for r in raters]), 0)
    n_rated = np.sum([~np.isnan(r["M"][:, 0]) for r in raters], 0)

    # ---- L4 reliability (films every rater scored)
    tot = np.stack([utility(zscore_cols(r["M"][:, :8]), W_BASE) +
                    np.where(np.isnan(r["M"][:, 0]), np.nan, 0) for r in raters])
    full = ~np.isnan(tot).any(0)
    ranks = np.stack([(-t[full]).argsort().argsort() + 1 for t in tot])
    out["kendall_W_totals"] = round(float(kendall_w(ranks)), 3)
    out["icc2k"] = {}
    for j, d in enumerate(DOM):
        Y = np.stack([r["M"][:, j] for r in raters], 1)
        ok = ~np.isnan(Y).any(1)
        out["icc2k"][d] = round(float(icc2k(Y[ok])), 3)
    # ceiling audit
    allv = np.concatenate([r["M"][:, :8].ravel() for r in raters]); allv = allv[~np.isnan(allv)]
    out["ceiling"] = {"pct_10": round(float((allv == 10).mean() * 100), 1),
                      "pct_ge9": round(float((allv >= 9).mean() * 100), 1),
                      "mean": round(float(allv.mean()), 2), "n_cells": int(allv.size),
                      "v2_pct_10": 45.3, "v2_pct_ge9": 86.0}

    # ---- L5 correlation audit + decorrelated weights
    X = np.where(np.isnan(DZ), 0, DZ)
    Cm = np.corrcoef(X.T)
    out["domain_corr"] = {f"{DOM[a]}-{DOM[b]}": round(float(Cm[a, b]), 2)
                          for a in range(8) for b in range(a + 1, 8) if abs(Cm[a, b]) >= 0.6}
    # effective weight: divide each domain's weight by its redundancy (sum of |corr| with others, weighted)
    red = np.array([1 + sum(max(0, Cm[a, b]) for b in range(8) if b != a) / 7 for a in range(8)])
    W_DEC = {d: W_BASE[d] / red[j] for j, d in enumerate(DOM)}

    # ---- L6 priors
    prior, prior_w, per_list = load_priors(ids)

    # ---- L7 fusion
    def fused(w=W_BASE, share=PRIOR_SHARE, DZ_=DZ):
        u = utility(DZ_, w)
        u = (u - u.mean()) / u.std()
        pr = np.where(np.isnan(prior), u, prior)       # no prior evidence -> panel only (no penalty)
        s = np.where(np.isnan(prior), 0, share * np.minimum(prior_w, 1.5) / 1.5)
        return (1 - s) * u + s * pr

    F0 = fused()
    MODE = os.environ.get("GATE_MODE", "strict")
    if MODE == "open":      # horror-thriller in the broad sense: combined share, neither side absent
        eligible = (H + T >= 2 * GATE) & (np.minimum(H, T) >= 4.0)
    else:                   # strict: film must be fully both
        eligible = (H >= GATE) & (T >= GATE)
    out["gate_mode"] = MODE
    to100 = lambda v: 50 + 15 * v      # display scale: mean film in this elite pool = 50

    # ---- L8 eligibility sensitivity
    elig_sens = {}
    for g in (4.5, 5.0, 5.5, 6.0, 6.5):
        e = (H >= g) & (T >= g)
        order = [i for i in np.argsort(-F0) if e[i]]
        elig_sens[str(g)] = [title(i) for i in order[:3]]
    out["eligibility_sensitivity_top3"] = elig_sens

    # ---- L9 Schulze tournament: each rater's weighted total + each prior list are ballots
    ballots = [tot[k] for k in range(K)] + [v for v in per_list.values()]
    sch_wins, dmat = schulze(ballots, N)

    # ---- L10 Monte Carlo
    SIMS = 20000
    elig_idx = np.where(eligible)[0]
    first = np.zeros(N); top3 = np.zeros(N); top10 = np.zeros(N)
    rank_samples = np.zeros((SIMS, N), dtype=np.int16)
    wv0 = np.array([W_BASE[d] for d in DOM])
    rater_Z = [zscore_cols(r["M"][:, :8]) for r in raters]
    rater_c = [np.nan_to_num(r["M"][:, 10], nan=2.0)[:, None] for r in raters]
    for s in range(SIMS):
        pick = rng.integers(0, K, K)                       # bootstrap raters
        num_ = 0; den = 0
        for k in pick:
            Z = rater_Z[k]; w = np.where(np.isnan(Z), 0, rater_c[k])
            num_ = num_ + np.nan_to_num(Z) * w; den = den + w
        with np.errstate(invalid="ignore", divide="ignore"):
            dz = num_ / den
        dz = dz + rng.normal(0, 0.15, dz.shape)            # residual rating noise
        w = dict(zip(DOM, rng.dirichlet(wv0 * 60)))         # weight uncertainty (~ +/-35% rel.)
        sc = fused(w, rng.uniform(0, 0.5), dz)
        sc_e = np.where(eligible, sc, -np.inf)
        order = np.argsort(-sc_e)
        rk = np.empty(N, dtype=np.int16); rk[order] = np.arange(1, N + 1)
        rank_samples[s] = rk
        first[order[0]] += 1; top3[order[:3]] += 1; top10[order[:10]] += 1

    # ---- L11 Pareto + minimax regret
    prof_scores = {p: fused(w) for p, w in PROFILES.items()}
    dom_mat = np.where(np.isnan(DZ), 0, DZ)
    pareto = []
    for i in elig_idx:
        dominated = any(np.all(dom_mat[j] >= dom_mat[i]) and np.any(dom_mat[j] > dom_mat[i])
                        for j in elig_idx if j != i)
        if not dominated:
            pareto.append(title(i))
    regret = np.zeros(N)
    for p, sc in prof_scores.items():
        best = sc[elig_idx].max()
        regret = np.maximum(regret, best - sc)
    regret_order = [i for i in np.argsort(regret) if eligible[i]]

    # ---- L12 purpose rankings / audits
    sd_tot = np.nanstd(tot, 0)
    order_main = [i for i in np.argsort(-F0) if eligible[i]]
    rows = []
    for rnk, i in enumerate(order_main, 1):
        rs = np.sort(rank_samples[:, i])
        rows.append(dict(
            rank=rnk, id=ids[i], title=title(i), year=year(i), country=films[ids[i]]["country"],
            score=round(float(to100(F0[i])), 1),
            panel_only=round(float(to100((utility(DZ, W_BASE)[i] - utility(DZ, W_BASE).mean()) / utility(DZ, W_BASE).std())), 1),
            p_first=round(100 * first[i] / SIMS, 2), p_top3=round(100 * top3[i] / SIMS, 1),
            p_top10=round(100 * top10[i] / SIMS, 1),
            rank_90ci=f"{int(rs[int(.05*SIMS)])}-{int(rs[int(.95*SIMS)])}",
            schulze_wins=int(sch_wins[i]), minimax_regret=round(float(regret[i]), 3),
            controversy_sd=round(float(sd_tot[i]), 2), raters=int(n_rated[i]),
            H=round(float(H[i]), 1), T=round(float(T[i]), 1),
            **{d: round(float(raw[i, j]), 2) for j, d in enumerate(DOM)}))
    out["main"] = rows
    out["ineligible"] = [dict(title=title(i), H=round(float(H[i]), 1), T=round(float(T[i]), 1),
                              score=round(float(to100(F0[i])), 1))
                         for i in np.argsort(-F0) if not eligible[i]]
    def top(sc, filt=lambda i: True, n=10):
        return [(title(i), year(i), round(float(to100(sc[i])), 1))
                for i in np.argsort(-sc) if eligible[i] and filt(i)][:n]
    out["purpose"] = {p: top(sc) for p, sc in prof_scores.items()}
    out["purpose"]["decorrelated"] = top(fused(W_DEC))
    out["purpose"]["panel_only_no_priors"] = top(fused(share=0))
    out["purpose"]["modern_2000plus"] = top(F0, lambda i: year(i) >= 2000)
    out["purpose"]["recent_2020plus"] = top(F0, lambda i: year(i) >= 2020)
    out["purpose"]["non_us"] = top(F0, lambda i: "US" not in films[ids[i]]["country"])
    in_prior = ~np.isnan(prior)
    out["purpose"]["overlooked_not_in_any_prior_list"] = top(F0, lambda i: not in_prior[i])
    out["pareto_front"] = pareto
    out["minimax_regret_top5"] = [(title(i), round(float(regret[i]), 3)) for i in regret_order[:5]]
    v2 = per_list["v2_balanced"]
    infl = [(title(i), int(round(float(N * (1 - 0.5 * (1 + math.erf(v2[i] / math.sqrt(2)))) + .5))),
             rows[[r["id"] for r in rows].index(ids[i])]["rank"] if eligible[i] else None)
            for i in range(N) if not np.isnan(v2[i])]
    out["v2_vs_v4_rank"] = infl
    out["schulze_top10"] = [title(i) for i in sorted(elig_idx, key=lambda i: -sch_wins[i])[:10]]
    out["head_to_head_raters_prefer_row_over_col"] = {}
    top5 = order_main[:6]
    for a in top5:
        out["head_to_head_raters_prefer_row_over_col"][title(a)] = {
            title(b): f"{int(dmat[a, b])}-{int(dmat[b, a])}" for b in top5 if b != a}
    out["weights_decorrelated"] = {d: round(v / sum(W_DEC.values()), 3) for d, v in W_DEC.items()}

    os.makedirs(os.path.join(ROOT, "output"), exist_ok=True)
    with open(os.path.join(ROOT, f"output/results_v4_{MODE}.json"), "w") as f:
        json.dump(out, f, indent=1)
    with open(os.path.join(ROOT, f"output/ranking_v4_{MODE}.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
    print(json.dumps({k: out[k] for k in ("raters", "kendall_W_totals", "icc2k", "ceiling")}, indent=1))
    for r in rows[:30]:
        print(f"{r['rank']:>2} {r['title'][:28]:28} {r['year']} {r['score']:>5} P1={r['p_first']:>5}% "
              f"T10={r['p_top10']:>5}% CI={r['rank_90ci']:>6} sch={r['schulze_wins']} sd={r['controversy_sd']}")


if __name__ == "__main__":
    main()

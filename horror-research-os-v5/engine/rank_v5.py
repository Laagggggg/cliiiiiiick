#!/usr/bin/env python3
"""Horror-Thriller Research OS V5 - four-layer evidence fusion.

Layer M  Methodology panel: 10 AI raters, each a different evaluation method (rank -> normal quantile)
Layer H  Real human signal: published critic polls + audience ratings (TSZDT, Sight&Sound, Letterboxd, IMDb, RT)
Layer S  Source critical balance: 400+ web sources, Laplace-smoothed positive share, dissent kept
Layer V  V4 prior: previous run's fused score
Fusion = weighted z-average over AVAILABLE layers (missing layer = unknown, weights renormalised).
Uncertainty: 20k sims - Dirichlet layer weights, rater bootstrap, source bootstrap, random human-metric dropout.
Run from horror-research-os-v5/:  python3 -I engine/rank_v5.py
"""
import csv, glob, json, math, os, re
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V4 = os.path.join(os.path.dirname(ROOT), "horror-research-os-v4/output/results_v4_open.json")
LW = dict(M=0.45, H=0.30, S=0.10, V=0.15)
PRIOR_N = 12   # Beta-prior strength for source stance (shrinks thin/one-sided samples)
POOL_P = 0.81  # pool-wide positive share (444+0.5*128)/606, used as prior mean
rng = np.random.default_rng(20261127)
SIMS = 20000


def nd(p):  # inverse normal via erfinv-free bisection (accurate enough)
    lo, hi = -8.0, 8.0
    for _ in range(60):
        mid = (lo + hi) / 2
        if 0.5 * (1 + math.erf(mid / math.sqrt(2))) < p: lo = mid
        else: hi = mid
    return (lo + hi) / 2


def z(v):
    v = np.asarray(v, float); m = np.nanmean(v); s = np.nanstd(v)
    return (v - m) / (s if s > 0 else 1)


def f(x):
    try:
        return float(re.sub(r"[^0-9.]", "", str(x))) if str(x).strip() else np.nan
    except ValueError:
        return np.nan


films = list(csv.DictReader(open(os.path.join(ROOT, "data/finalists.csv"))))
ids = [int(r["id"]) for r in films]; N = len(ids); ix = {i: k for k, i in enumerate(ids)}
T = {int(r["id"]): r["title"] for r in films}

# ---------- Layer M: methodology raters
raters, rnames, reasons = [], [], {}
for p in sorted(glob.glob(os.path.join(ROOT, "raters/r*.csv")), key=lambda s: int(re.findall(r"r(\d+)\.csv", s)[0])):
    rk = np.full(N, np.nan)
    for row in csv.DictReader(open(p)):
        i = int(row["id"])
        if i in ix:
            rk[ix[i]] = float(row["rank"]); reasons.setdefault(i, {})[os.path.basename(p)[:-4]] = row["reason"]
    q = np.array([nd(1 - (r - 0.5) / N) if not np.isnan(r) else np.nan for r in rk])
    raters.append(q); rnames.append(os.path.basename(p)[:-4])
R = np.array(raters)                       # raters x films (quantile z)
K = len(R)
M = np.nanmean(R, 0)

# Kendall's W on ranks
RK = np.array([(-r).argsort().argsort() + 1 for r in np.nan_to_num(R, nan=-9)])
W = 12 * ((RK.sum(0) - K * (N + 1) / 2) ** 2).sum() / (K ** 2 * (N ** 3 - N))
# pairwise rater agreement (Spearman) -> methodological diversity
sp = [np.corrcoef(RK[a], RK[b])[0, 1] for a in range(K) for b in range(a + 1, K)]

# ---------- Layer H: human signals
H = np.full(N, np.nan); Hparts = np.full((N, 6), np.nan); hraw = {}
hp = os.path.join(ROOT, "data/human_signals.csv")
if os.path.exists(hp):
    for row in csv.DictReader(open(hp)):
        i = int(row["film_id"])
        if i not in ix: continue
        k = ix[i]; hraw[i] = row
        t = f(row["tszdt_rank"]); s = f(row["ss2022_rank"])
        Hparts[k] = [-math.log(t) if t == t and t > 0 else np.nan,
                     -math.log(s) if s == s and s > 0 else np.nan,
                     f(row["letterboxd_avg"]), f(row["imdb_rating"]), f(row["rt_critics"]), f(row["rt_audience"])]
    HZ = np.column_stack([z(Hparts[:, j]) if np.sum(~np.isnan(Hparts[:, j])) >= 5
                          else np.full(N, np.nan) for j in range(6)])   # <5 values: cannot standardise
    H = np.array([np.nanmean(r) if np.any(~np.isnan(r)) else np.nan for r in HZ])

# ---------- Layer S: sources
src = []
for p in glob.glob(os.path.join(ROOT, "sources/batch*_sources.csv")):
    src += list(csv.DictReader(open(p)))
byf = {i: [] for i in ids}
for s in src:
    try:
        i = int(s["film_id"])
    except (ValueError, KeyError):
        continue
    if i in byf: byf[i].append(s)
STANCE = {"positive": 1.0, "mixed": 0.5, "negative": 0.0}


def src_score(rows):
    v = [STANCE.get(r["stance"].strip().lower(), np.nan) for r in rows]
    v = [x for x in v if x == x]
    if not v: return np.nan
    p = (sum(v) + PRIOR_N * POOL_P) / (len(v) + PRIOR_N)
    return math.log(p / (1 - p))


S = z([src_score(byf[i]) for i in ids])
urls = {s["url"].strip() for s in src if s.get("url")}
hurls = set()
hs = os.path.join(ROOT, "sources/human_signal_sources.csv")
if os.path.exists(hs):
    hurls = {r["url"].strip() for r in csv.DictReader(open(hs)) if r.get("url")}

# ---------- Layer V: V4 prior
V = np.full(N, np.nan)
if os.path.exists(V4):
    o = json.load(open(V4))
    for r in o["main"]:
        if r["id"] in ix: V[ix[r["id"]]] = r["score"]
    tmap = {T[i]: i for i in ids}
    for r in o["ineligible"]:
        if r["title"] in tmap and np.isnan(V[ix[tmap[r["title"]]]]): V[ix[tmap[r["title"]]]] = r["score"]
V = z(V)


def fuse(Ml, Hl, Sl, Vl, w=LW):
    L = np.vstack([Ml, Hl, Sl, Vl]); wv = np.array([w["M"], w["H"], w["S"], w["V"]])[:, None]
    ww = np.where(np.isnan(L), 0, wv)
    return (np.nan_to_num(L) * ww).sum(0) / ww.sum(0)


F0 = fuse(M, H, S, V)
order = np.argsort(-F0)

# ---------- Monte Carlo
first = np.zeros(N); top3 = np.zeros(N); top10 = np.zeros(N); RS = np.zeros((SIMS, N), np.int16)
base = np.array([LW["M"], LW["H"], LW["S"], LW["V"]])
for s in range(SIMS):
    w = dict(zip("MHSV", rng.dirichlet(base * 40)))
    Mb = np.nanmean(R[rng.integers(0, K, K)], 0)
    Sb = z([src_score([r[j] for j in rng.integers(0, len(r), len(r))]) if r else np.nan
             for r in (byf[i] for i in ids)])
    keep = rng.random(6) > 0.3
    if not keep.any(): keep[rng.integers(0, 6)] = True
    if os.path.exists(hp):
        Hb = np.array([np.nanmean(r[keep]) if np.any(~np.isnan(r[keep])) else np.nan for r in HZ])
    else:
        Hb = H
    sc = fuse(Mb, Hb, Sb, V, w)
    o_ = np.argsort(-sc); rk = np.empty(N, np.int16); rk[o_] = np.arange(1, N + 1); RS[s] = rk
    first[o_[0]] += 1; top3[o_[:3]] += 1; top10[o_[:10]] += 1

# ---------- layer-wise ranks + ablations
def rk_of(v):
    v = np.where(np.isnan(v), -99, v); r = np.empty(N, int); r[np.argsort(-v)] = np.arange(1, N + 1); return r
layer_rank = {k: rk_of(v) for k, v in dict(M=M, H=H, S=S, V=V).items()}
ablate = {}
for drop in "MHSV":
    w = dict(LW); w[drop] = 0
    o_ = np.argsort(-fuse(M, H, S, V, w)); ablate[f"without_{drop}"] = [T[ids[i]] for i in o_[:5]]
# Schulze over methodology ballots
d = np.zeros((N, N))
for r in R:
    for a in range(N):
        for b in range(N):
            if a != b and r[a] > r[b]: d[a, b] += 1
p = np.where(d > d.T, d, 0)
for i in range(N):
    for j in range(N):
        if i != j:
            for k in range(N):
                if k not in (i, j): p[j, k] = max(p[j, k], min(p[j, i], p[i, k]))
sw = np.array([sum(p[i, j] > p[j, i] for j in range(N) if j != i) for i in range(N)])
first_votes = {T[ids[i]]: int(((RK == 1)[:, i]).sum()) for i in range(N) if ((RK == 1)[:, i]).sum()}

rows = []
for n, i in enumerate(order, 1):
    fid = ids[i]; rs = np.sort(RS[:, i]); sr = byf[fid]
    st = [x["stance"].strip().lower() for x in sr]
    rows.append(dict(rank=n, id=fid, title=T[fid], score=round(50 + 15 * float(F0[i]), 1),
                     p_first=round(100 * first[i] / SIMS, 1), p_top3=round(100 * top3[i] / SIMS, 1),
                     p_top10=round(100 * top10[i] / SIMS, 1),
                     ci90=f"{rs[int(.05*SIMS)]}-{rs[int(.95*SIMS)]}",
                     rank_M=int(layer_rank["M"][i]), rank_H=int(layer_rank["H"][i]) if not np.isnan(H[i]) else None,
                     rank_S=int(layer_rank["S"][i]), rank_V=int(layer_rank["V"][i]) if not np.isnan(V[i]) else None,
                     schulze=int(sw[i]), rater_ranks=[int(x) for x in RK[:, i]],
                     n_sources=len(sr), pos=st.count("positive"), mixed=st.count("mixed"), neg=st.count("negative"),
                     non_english=sum(1 for x in sr if x.get("language", "").strip().lower() not in ("en", "english", "")),
                     human=hraw.get(fid, {})))
top10i = order[:10]
h2h = {T[ids[a]]: {T[ids[b]]: f"{int(d[a,b])}-{int(d[b,a])}" for b in top10i if b != a} for a in top10i}
out = dict(raters=K, rater_names=rnames, kendall_W=round(float(W), 3),
           mean_pairwise_spearman=round(float(np.mean(sp)), 3), min_pairwise_spearman=round(float(np.min(sp)), 3),
           first_place_votes=first_votes,
           sources_rows=len(src), sources_unique_urls=len(urls), human_signal_urls=len(hurls),
           total_unique_urls=len(urls | hurls),
           fetched=sum(1 for s in src if s.get("verified", "").strip() == "fetched"),
           stance_counts={k: sum(1 for s in src if s.get("stance", "").strip().lower() == k) for k in STANCE},
           ablations=ablate, h2h_methodology_votes=h2h, main=rows,
           reasons={T[i]: reasons.get(i, {}) for i in [ids[j] for j in top10i]})
json.dump(out, open(os.path.join(ROOT, "output/results_v5.json"), "w"), indent=1, default=str)
with open(os.path.join(ROOT, "output/ranking_v5.csv"), "w", newline="") as fh:
    wr = csv.writer(fh); wr.writerow(["rank", "title", "score", "p_first", "p_top10", "ci90", "rank_M", "rank_H", "rank_S", "rank_V", "n_sources", "pos", "mixed", "neg"])
    for r in rows: wr.writerow([r[k] for k in ["rank", "title", "score", "p_first", "p_top10", "ci90", "rank_M", "rank_H", "rank_S", "rank_V", "n_sources", "pos", "mixed", "neg"]])
print({k: out[k] for k in ["raters", "kendall_W", "mean_pairwise_spearman", "min_pairwise_spearman", "first_place_votes", "sources_rows", "sources_unique_urls", "human_signal_urls", "total_unique_urls", "fetched", "stance_counts"]})
print(json.dumps(ablate))
for r in rows[:20]:
    print(f"{r['rank']:>2} {r['title'][:26]:26} {r['score']:>5} P1={r['p_first']:>5}% T10={r['p_top10']:>5}% CI={r['ci90']:>6} "
          f"M{r['rank_M']:>2} H{str(r['rank_H']):>4} S{r['rank_S']:>2} V{str(r['rank_V']):>4} src={r['n_sources']} ({r['pos']}/{r['mixed']}/{r['neg']}) {r['rater_ranks']}")

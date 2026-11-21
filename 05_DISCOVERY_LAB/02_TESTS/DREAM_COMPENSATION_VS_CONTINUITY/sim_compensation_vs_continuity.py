#!/usr/bin/env python3
"""Synthetic power / false-positive study: Jungian compensation vs continuity (DISC-DEC-158).

SYNTHETIC ONLY. No real data. Seeds: block 20260956000-20260956999 (one rng per cell).

Latent waking attitude A ~ N(0,1). Observed waking score w = A + noise (reliability rho_w).
Observed dream score D = f(A) + e, then measured with reliability rho_D (annotator noise).
All of w and D are z-scored in-sample before testing (what an analyst would do).

Generators
  CONT  : D = +b A                              (continuity)
  COMPG : D = -b A                              (global compensation)
  COMPT : D = +b A for |A|<=tau, -b A beyond    (Jung: compensation only for one-sided attitude)
  NULL  : D = 0
  MIX   : fraction PI of persons compensate globally, the rest continue (heterogeneity)

Two tests of "compensation" on the tail subset T = {|w| > tau}, s = sign(w):
  NAIVE diff : one-sided t-test mean( s * (D - w) ) < 0   ("dream less extreme / opposite to waking")
  SIGN       : one-sided t-test mean( s * D ) < 0         (conditional mean opposite in sign)
Global continuity test: OLS slope of D on w > 0 (one-sided).

Pre-declared decision rule (alpha = 0.025 per one-sided test, Bonferroni for the 2 tail/global tests):
  COMP_SUPPORTED : SIGN tail mean significantly < 0
  CONT_SUPPORTED : global slope significantly > 0 AND tail SIGN not significantly < 0
  NO_DISTINGUISH : otherwise
"""
from __future__ import annotations

import json
import sys

import numpy as np
from scipy import stats

BASE = 20260956000
TAU = 1.0
ALPHA = 0.025
BETA = 0.3
PI_MIX = 0.3
MODELS = ["CONT", "COMPG", "COMPT", "NULL", "MIX"]
NS = [100, 200, 500, 1000, 3000]
RHOS = [1.0, 0.8, 0.6]
RHO_D = 0.7
REPS = 400


def gen(model: str, n: int, rho_w: float, rng: np.random.Generator):
    A = rng.standard_normal(n)
    e = rng.standard_normal(n)
    if model == "CONT":
        D = BETA * A + e
    elif model == "COMPG":
        D = -BETA * A + e
    elif model == "COMPT":
        D = np.where(np.abs(A) <= TAU, BETA * A, -BETA * A) + e
    elif model == "NULL":
        D = e
    elif model == "MIX":
        comp = rng.random(n) < PI_MIX
        D = np.where(comp, -BETA * A, BETA * A) + e
    else:
        raise ValueError(model)
    noise_w = np.sqrt((1 - rho_w) / rho_w) if rho_w < 1 else 0.0
    w = A + noise_w * rng.standard_normal(n)
    # annotator noise on the dream score, reliability RHO_D relative to its own variance
    vD = D.var()
    D = D + np.sqrt(vD * (1 - RHO_D) / RHO_D) * rng.standard_normal(n)
    z = lambda x: (x - x.mean()) / x.std()
    return z(w), z(D)


def one_sided_t(x: np.ndarray, side: str):
    """H1: mean<0 (side='neg') or mean>0 (side='pos'); returns p."""
    if x.size < 5:
        return 1.0
    t = stats.ttest_1samp(x, 0.0)
    p2, tt = t.pvalue, t.statistic
    return p2 / 2 if ((tt < 0) == (side == "neg")) else 1 - p2 / 2


def verdicts(w: np.ndarray, D: np.ndarray):
    tail = np.abs(w) > TAU
    s = np.sign(w[tail])
    p_naive = one_sided_t(s * (D[tail] - w[tail]), "neg")
    p_sign = one_sided_t(s * D[tail], "neg")
    sl = stats.linregress(w, D)
    p_slope = sl.pvalue / 2 if sl.slope > 0 else 1 - sl.pvalue / 2
    comp = p_sign < ALPHA
    cont = (p_slope < ALPHA) and not comp
    verdict = "COMP" if comp else ("CONT" if cont else "ND")
    return dict(naive=p_naive < ALPHA, sign=comp, slope_pos=p_slope < ALPHA, verdict=verdict,
                n_tail=int(tail.sum()))


def main():
    out = {}
    cell = 0
    print("model   rho_w     N  naive_COMP sign_COMP | COMP  CONT  ND   (reps=%d, tau=%.1f, beta=%.2f, rho_D=%.1f)" % (REPS, TAU, BETA, RHO_D))
    for model in MODELS:
        for rho in RHOS:
            for n in NS:
                seed = BASE + cell
                assert seed <= BASE + 999
                rng = np.random.default_rng(seed)
                cnt = dict(naive=0, sign=0, COMP=0, CONT=0, ND=0)
                for _ in range(REPS):
                    w, D = gen(model, n, rho, rng)
                    r = verdicts(w, D)
                    cnt["naive"] += r["naive"]
                    cnt["sign"] += r["sign"]
                    cnt[r["verdict"]] += 1
                key = f"{model}|rho={rho}|N={n}"
                out[key] = dict(seed=seed, **{k: v / REPS for k, v in cnt.items()})
                print(f"{model:6s} {rho:5.1f} {n:6d}   {cnt['naive']/REPS:6.3f}     {cnt['sign']/REPS:6.3f}   | "
                      f"{cnt['COMP']/REPS:5.2f} {cnt['CONT']/REPS:5.2f} {cnt['ND']/REPS:5.2f}  seed={seed}")
                cell += 1
    json.dump(out, open(sys.argv[1] if len(sys.argv) > 1 else "sim_results.json", "w"), indent=1)


if __name__ == "__main__":
    main()

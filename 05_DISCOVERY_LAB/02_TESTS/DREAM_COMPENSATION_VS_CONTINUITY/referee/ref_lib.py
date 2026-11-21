"""Reimplementacao independente (arbitro). Vetorizada: matrizes reps x N."""
import numpy as np
from scipy import stats

def zrow(x):
    return (x - x.mean(1, keepdims=True)) / x.std(1, keepdims=True)

def gen(model, reps, n, rho_w, rng, beta=0.3, tau=1.0, pi=0.3, rho_D=0.7,
        A_dist="norm", noise_corr=0.0, bias_w=0.0, quad=0.0, tau_gen=None, w_second=False):
    tg = tau if tau_gen is None else tau_gen
    if A_dist == "norm":
        A = rng.standard_normal((reps, n))
    else:  # skewed, standardised gamma(shape 2)
        g = rng.gamma(2.0, 1.0, (reps, n)); A = (g - 2.0) / np.sqrt(2.0)
    e = rng.standard_normal((reps, n))
    if model == "CONT": D = beta * A + e
    elif model == "COMPG": D = -beta * A + e
    elif model == "COMPT": D = np.where(np.abs(A) <= tg, beta * A, -beta * A) + e
    elif model == "NULL": D = e.copy()
    elif model == "MIX":
        c = rng.random((reps, n)) < pi
        D = np.where(c, -beta * A, beta * A) + e
    else: raise ValueError(model)
    D = D + quad * (A**2 - 1)
    sw = np.sqrt((1 - rho_w) / rho_w)
    z2 = rng.standard_normal((reps, n))
    nw = sw * (np.sqrt(1 - noise_corr**2) * z2 + noise_corr * (-e))  # corr(noise_w, -e)=noise_corr
    # noise_corr>0: waking noise anti-correlated with dream residual e
    w = A + nw
    # annotator noise with theoretical (not sample) variance
    varD = beta**2 + 1.0 + (quad**2) * 2.0
    D = D + np.sqrt(varD * (1 - rho_D) / rho_D) * rng.standard_normal((reps, n))
    D = D + bias_w * w            # annotator bias correlated with waking score
    out = [zrow(w), zrow(D)]
    if w_second:
        w2 = A + sw * rng.standard_normal((reps, n))
        out.append(zrow(w2))
    return out

def tmean(x, m, side="neg"):
    """one-sided t test of mean over masked entries per row. returns p array"""
    k = m.sum(1)
    xm = np.where(m, x, 0.0)
    mu = xm.sum(1) / np.maximum(k, 1)
    var = (np.where(m, (x - mu[:, None])**2, 0.0)).sum(1) / np.maximum(k - 1, 1)
    t = mu / np.sqrt(var / np.maximum(k, 1))
    p = stats.t.cdf(t, np.maximum(k - 1, 1)) if side == "neg" else stats.t.sf(t, np.maximum(k - 1, 1))
    return np.where(k < 5, 1.0, p), mu

def slope_p_pos(w, D):
    n = w.shape[1]
    r = (w * D).mean(1) / (w.std(1) * D.std(1))
    t = r * np.sqrt((n - 2) / (1 - r**2))
    return stats.t.sf(t, n - 2), r

def run(w, D, tau=1.0, alpha=0.025, w2=None):
    tail = np.abs(w) > tau
    s = np.sign(w)
    p_sign, mu_sign = tmean(s * D, tail)
    p_naive, _ = tmean(s * (D - w), tail)
    p_slope, r = slope_p_pos(w, D)
    comp = p_sign < alpha
    cont = (p_slope < alpha) & ~comp
    res = dict(sign=comp.mean(), naive=(p_naive < alpha).mean(),
               COMP=comp.mean(), CONT=cont.mean(), ND=(~comp & ~cont).mean(), mu_sign=mu_sign.mean(),
               r=r.mean())
    return res

def alt_tests(w, D, tau=1.0, alpha=0.025):
    """versoes razoaveis por diferenca"""
    tail = np.abs(w) > tau; core = ~tail; s = np.sign(w)
    # (a) residuo da regressao GLOBAL em w
    b = (w * D).mean(1, keepdims=True) / (w * w).mean(1, keepdims=True)
    pa, _ = tmean(s * (D - b * w), tail)
    # (b) extrapolacao do ajuste do nucleo (|w|<=tau) para a cauda
    cw = np.where(core, w, 0); cD = np.where(core, D, 0)
    bc = (cw * cD).sum(1, keepdims=True) / (cw * cw).sum(1, keepdims=True)
    pb, _ = tmean(s * (D - bc * w), tail)
    return (pa < alpha).mean(), (pb < alpha).mean()

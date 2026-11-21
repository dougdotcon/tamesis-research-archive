import numpy as np, sys
sys.path.insert(0,'.')
from ref_lib import *
from scipy import stats
tau=1.0
Ew = 2*stats.norm.pdf(tau)/(2*stats.norm.sf(tau))
print("E|w| | |w|>1 analytic =",Ew)
rng=np.random.default_rng(777002)
# derivation check: z-scored (w,D) bivariate normal corr r  -> E[s(D-w)|tail] = (r-1)Ew
for r in [0,0.1,0.24,0.5,0.9,0.99]:
    w=rng.standard_normal(4_000_000); D=r*w+np.sqrt(1-r*r)*rng.standard_normal(w.size)
    t=np.abs(w)>tau; print(f"r={r}: MC {np.mean(np.sign(w[t])*(D[t]-w[t])):.4f}  analytic {(r-1)*Ew:.4f}")
# nonlinear E[D|w]: formula only holds for linear regression. COMPT:
w,D = gen("COMPT",1,2_000_000,1.0,rng,rho_D=1.0)  # z-scored
t=np.abs(w[0])>tau; r=np.corrcoef(w[0],D[0])[0,1]
print("COMPT rho=1,no annot noise: r=%.3f  MC E[s(D-w)|tail]=%.3f ; (r-1)Ew=%.3f (formula not applicable, nonlinear)"%(r,np.mean(np.sign(w[0][t])*(D[0][t]-w[0][t])),(r-1)*Ew))
print("\nDIFFERENCE-TEST VARIANTS (reps=3000,N=500,rho_w=0.6 / 1.0). cols: naive, resid-global, core-extrapolation, sign")
for rho in [1.0,0.6]:
  for m in ["CONT","NULL","COMPT","COMPG","MIX"]:
    w,D,w2=gen(m,3000,500,rho,rng,w_second=True)
    a,b=alt_tests(w,D)
    r=run(w,D)
    # naive but with selection on independent w2 and difference to w1 (same scale)
    tail=np.abs(w2)>1; p,_=tmean(np.sign(w2)*(D-w),tail); n2=(p<.025).mean()
    print(f"rho={rho} {m:5s} naive={r['naive']:.3f} naive_indepsel={n2:.3f} resid_global={a:.3f} core_extrap={b:.3f} sign={r['sign']:.3f}")

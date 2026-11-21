import numpy as np, sys
sys.path.insert(0,'.')
from ref_lib import *
from scipy import stats
rng=np.random.default_rng(777005)
R=1500
print("pi sweep, N=3000, rho_w=.6 (aggregate coef (1-2pi)*beta)")
for pi in [0.1,0.3,0.45,0.5,0.55,0.7]:
    w,D=gen("MIX",R,3000,0.6,rng,pi=pi); r=run(w,D)
    print(f"pi={pi}: COMP={r['COMP']:.3f} CONT={r['CONT']:.3f} ND={r['ND']:.3f}")
# Heterogeneity detectable cross-sectionally? corr(D^2 residual, w^2): test slope of resid^2 on w^2 (Breusch-Pagan style), one-sided >0
def bp(w,D):
    b=(w*D).mean(1,keepdims=True)/(w*w).mean(1,keepdims=True); e=D-b*w
    r=np.array([stats.pearsonr(e[i]**2,w[i]**2)[1:] [0] if False else 0 for i in range(0)]) if False else None
    x=w**2; y=e**2
    xc=x-x.mean(1,keepdims=True); yc=y-y.mean(1,keepdims=True)
    rr=(xc*yc).sum(1)/np.sqrt((xc**2).sum(1)*(yc**2).sum(1)); n=w.shape[1]
    t=rr*np.sqrt((n-2)/(1-rr**2)); return (stats.t.sf(t,n-2)<0.025).mean()
print("power of variance-heterogeneity (BP-type) test; MIX vs CONT, rho_w=1")
for n in [500,3000,10000]:
    R2 = 600 if n<10000 else 200
    w,D=gen("MIX",R2,n,1.0,rng); w0,D0=gen("CONT",R2,n,1.0,rng)
    print(f"N={n}: MIX power={bp(w,D):.3f}  CONT size={bp(w0,D0):.3f}")
# unequal magnitudes: continuers beta_c=.3 (70%), compensators beta=-0.6 (30%) => aggregate ~0.03
def mixgen(reps,n,rho,bc,bk,pi):
    A=rng.standard_normal((reps,n)); e=rng.standard_normal((reps,n)); c=rng.random((reps,n))<pi
    D=np.where(c,bk*A,bc*A)+e
    w=A+np.sqrt((1-rho)/rho)*rng.standard_normal((reps,n))
    D=D+np.sqrt(D.var()*(0.3/0.7))*rng.standard_normal((reps,n)); return zrow(w),zrow(D)
print("unequal magnitude MIX, N=3000 rho_w=.6, pi=.3")
for bk in [-0.3,-0.45,-0.6,-0.9]:
    w,D=mixgen(R,3000,0.6,0.3,bk,0.3); r=run(w,D); agg=0.7*0.3+0.3*bk
    print(f"beta_comp={bk}: aggregate={agg:+.3f}  COMP={r['COMP']:.3f} CONT={r['CONT']:.3f} ND={r['ND']:.3f}")

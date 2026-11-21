import numpy as np, sys
sys.path.insert(0,'.')
from ref_lib import *
from scipy import stats
def tail_shift_test(w,D,tau=1.0,alpha=0.025):
    """D = a + b w + g * s*1{|w|>tau} + e ; one-sided H1: g<0. 'difference vs linear extrapolation' with proper SE"""
    reps,n=w.shape
    tail=(np.abs(w)>tau); s=np.sign(w)*tail
    X=np.stack([np.ones_like(w),w,s],-1)          # reps,n,3
    XtX=np.einsum('rni,rnj->rij',X,X); Xty=np.einsum('rni,rn->ri',X,D)
    beta=np.linalg.solve(XtX,Xty[...,None])[...,0]
    res=D-np.einsum('rni,ri->rn',X,beta)
    s2=(res**2).sum(1)/(n-3)
    inv=np.linalg.inv(XtX); se=np.sqrt(s2*inv[:,2,2])
    t=beta[:,2]/se; p=stats.t.cdf(t,n-3)
    return (p<alpha).mean()
rng=np.random.default_rng(777003)
print("tail-shift (proper difference-from-linear-extrapolation) test; reps=3000 N=500")
for rho in [1.0,0.6]:
  for m in ["CONT","NULL","COMPT","COMPG","MIX"]:
    w,D=gen(m,3000,500,rho,rng)
    print(f"rho={rho} {m:5s} tailshift={tail_shift_test(w,D):.3f} sign={run(w,D)['sign']:.3f}")
print("N=1000")
for m in ["CONT","NULL","COMPT"]:
    w,D=gen(m,2000,1000,0.6,rng); print(m, tail_shift_test(w,D), run(w,D)['sign'])

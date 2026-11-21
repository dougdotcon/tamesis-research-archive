import numpy as np, sys
sys.path.insert(0,'.')
from ref_lib import *
from scipy import stats
rng=np.random.default_rng(777004)
R=2000
def show(tag,m,n=500,rho=0.6,**kw):
    w,D=gen(m,R,n,rho,rng,**kw); r=run(w,D)
    # global negative slope test
    ps,rr=slope_p_pos(w,-D)  # H1 slope<0
    print(f"{tag:58s} COMP={r['COMP']:.3f} CONT={r['CONT']:.3f} ND={r['ND']:.3f} globneg={(ps<.025).mean():.3f}")
print("== A. size under CONT/NULL as beta varies (structural zero?)")
for b in [0.0,0.02,0.05,0.1,0.3]:
    show(f"CONT beta={b}","CONT",beta=b)
print("== B. correlated noise between w measurement error and dream residual (NULL / CONT beta=.3)")
for k in [0.2,0.5]:
    show(f"NULL  noise_corr={k} (w noise anti-corr with e)","NULL",noise_corr=k)
    show(f"CONT  noise_corr={k}","CONT",noise_corr=k)
    show(f"NULL  noise_corr=-{k} (positively corr)","NULL",noise_corr=-k)
print("== C. annotator bias correlated with waking score (D_obs += g*w)")
for g in [-0.3,-0.15,0.15,0.3]:
    show(f"CONT beta=.3 bias g={g}","CONT",bias_w=g)
    show(f"NULL bias g={g}","NULL",bias_w=g)
for g in [0.15,0.3]:
    show(f"COMPG beta=.3 bias g={g} (masks comp)","COMPG",bias_w=g)
print("== D. non-linearity / skew: D = quad*(A^2-1)+..., A skewed gamma, no true linear effect")
for q in [-0.3,-0.15,0.15,0.3]:
    show(f"NULL-ish skewed A quad={q}","NULL",A_dist="skew",quad=q)
    show(f"NULL-ish normal A quad={q}","NULL",A_dist="norm",quad=q)
print("== E. tau mismatch: generator COMPT with tau_gen, test tau=1")
for tg in [1.0,1.5,2.0,2.5]:
    show(f"COMPT tau_gen={tg}, N=500 rho=1","COMPT",rho=1.0,tau_gen=tg)
    show(f"COMPT tau_gen={tg}, N=1000 rho=.6","COMPT",n=1000,tau_gen=tg)
print("== F. global-vs-tail: power of simple global negative-slope test vs tail sign under COMPT")
for n,rho in [(500,0.6),(500,0.8),(1000,0.6)]:
    show(f"COMPT N={n} rho={rho}","COMPT",n=n,rho=rho)
print("== G. heavy-tailed A (t3) skip. Annotator reliability lower rho_D=0.4, NULL / CONT")
show("NULL rho_D=.4","NULL",rho_D=0.4); show("CONT rho_D=.4","CONT",rho_D=0.4)

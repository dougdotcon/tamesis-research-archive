import numpy as np, sys
sys.path.insert(0,'.')
from ref_lib import *
rng = np.random.default_rng(777001)
print("T1: reps=4000 N=500 rho_w=0.6; (ATTEMPT: CONT COMP0 CONT.99; NULL sign.033 CONT.03; COMPT .67; MIX COMP0 CONT.39 ND.61)")
for m in ["CONT","NULL","COMPT","COMPG","MIX"]:
    for n,rho,reps in [(500,0.6,4000),(500,1.0,4000),(3000,0.6,1500),(100,0.6,4000)]:
        w,D = gen(m,reps,n,rho,rng)
        r = run(w,D)
        se = np.sqrt(0.25/reps)
        print(f"{m:5s} N={n:4d} rho={rho} COMP={r['COMP']:.3f} CONT={r['CONT']:.3f} ND={r['ND']:.3f} naive={r['naive']:.3f} (SE<={se:.3f})")

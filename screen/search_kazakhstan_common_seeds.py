"""Search Dataset_2_Kazakhstan.csv for the Shanghai recipe under other seeds and generators.

np.random.choice(codes, n, p) assigns each row the code whose cumulative-probability interval
holds that row's uniform draw, so within one column the codes must rise with the draws. For each
of the 1,105 seeds in screen/seeds_tested.txt (the detector's common-seed list), for NumPy
RandomState, NumPy default_rng (PCG64) and Python's random module, and for every start position
0-59,849 in the first 60,000 uniforms, the script tests columns Q5, Q9 and Q6: first that the
rows with the lowest code in the first 150 rows all have smaller draws than the rows with the
highest code, then, if so, the whole 611-row column. A full match prints HIT.
Positive control: `python screen/search_kazakhstan_common_seeds.py Dataset_1_Shanghai.csv 42` prints
HIT legacy 42 Q5 0, HIT legacy 42 Q9 2633 and HIT legacy 42 Q6 1237.
Usage: python screen/search_kazakhstan_common_seeds.py [csv] [single seed]
"""
import sys as _sys
import json, numpy as np, pandas as pd, random, sys
from numpy.lib.stride_tricks import sliding_window_view as sw
seeds=[int(s) for s in open('screen/seeds_tested.txt')]
d=pd.read_csv(_sys.argv[1] if len(_sys.argv) > 1 else 'Dataset_2_Kazakhstan.csv'); n=len(d)
L=60000; K=150
tests=[]
for c in ['Q5','Q9','Q6']:
    x=d[c].values[:K]; lo=np.where(x==x.min())[0]; hi=np.where(x==x.max())[0]; tests.append((c,lo,hi))
def full(x,uu): return int((np.diff(x[np.argsort(uu,kind='stable')])<0).sum())
def scan(g,s,u):
    W=sw(u,K)
    for c,lo,hi in tests:
        for o in np.where(W[:,lo].max(1)<W[:,hi].min(1))[0]:
            if o+n<=len(u):
                v=full(d[c].values,u[o:o+n])
                if v==0: print('HIT',g,s,c,o,flush=True)
for s in (seeds if len(_sys.argv) < 3 else [int(_sys.argv[2])]):
    scan('legacy',s,np.random.RandomState(s).random_sample(L))
    scan('pcg',s,np.random.default_rng(s).random(L))
    r=random.Random(s); scan('pyrandom',s,np.array([r.random() for _ in range(L)]))
print('done',flush=True)

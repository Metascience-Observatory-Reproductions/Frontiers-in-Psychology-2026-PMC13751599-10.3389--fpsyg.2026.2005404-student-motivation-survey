"""Search Dataset_2_Kazakhstan.csv column Q5 as the first draw of seeds 0-199,999 (NumPy RandomState)
and 0-29,999 (NumPy default_rng). A seed is listed if fewer than 3 rows are out of order when the
column is sorted by the seed's first 611 uniforms. Output: two lists, both empty.
"""
import pandas as pd, numpy as np
d=pd.read_csv('Dataset_2_Kazakhstan.csv'); n=len(d)
x=d.Q5.values
def viol(uu): return int((np.diff(x[np.argsort(uu,kind='stable')])<0).sum())
hits=[]
for s in range(0,200000):
    if viol(np.random.RandomState(s).random_sample(n))<3: hits.append(('legacy',s))
print(hits,flush=True)
for s in range(0,30000):
    if viol(np.random.default_rng(s).random(n))<3: hits.append(('pcg',s))
print(hits)

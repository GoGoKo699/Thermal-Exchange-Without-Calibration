import math
import numpy as np
from scipy.optimize import linear_sum_assignment

tested = 0
for n in range(1, 6):
    for h in range(2*n+1):
        g = [math.comb(n,k)*math.comb(n,h-k) if 0 <= h-k <= n else 0 for k in range(n+1)]
        x = np.repeat(np.arange(n+1),g)
        w = np.exp(0.7*x)
        w /= sum(w)
        for d in range(1,n+2):
            W = max(sum(g[j:j+d]) for j in range(n+1))
            R = min(len(x)/2,len(x)-W)
            z = int(R)
            rank = w[len(x)-z:].sum() + (R-z)*w[len(x)-z-1]
            down = x[:,None]-x[None,:]
            score = (w[:,None]*(down>=d) + w[::-1,None]*(down<=-d))/2
            match = linear_sum_assignment(-score)
            assert abs(rank-score[match].sum()) < 1e-11
            tested += 1
print("Shell and threshold pairs", tested)

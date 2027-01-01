"""Which burst lengths protect an unambiguous locator?"""
from math import cos, pi
import numpy as np

n = 1200
for a, b in ((1, 4), (2, 5)):
    w = n*a//b
    d = np.minimum(np.minimum(np.arange(n), n-np.arange(n)), w)
    K = (1-2*(n-1)*d/(w*(n-w))
         +(n-1)*(n-2)*d*(d-1)/(w*(w-1)*(n-w)*(n-w-1)))
    score = w*np.fft.fft(K).real.min()
    beta = n/(n-w)
    z = w/(n-w)
    u = -min(cos(2*pi*a*j/b) for j in range(b))
    assert (u < .99) == (b % 2 == 1)
    assert abs(score-beta*(1-z*u)) < .03
    print(a, b, "scaled minimum", score, "limit", beta*(1-z*u))
print("OK")

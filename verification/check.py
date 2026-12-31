"""Direct weight-space spin projections, plus Fourier checks at large width. Requires NumPy."""
import itertools
import math
import numpy as np


def gram_sector(n, w, j):
    d = np.minimum(np.minimum(np.arange(n), np.arange(n, 0, -1)), w).astype(float)
    term = np.ones(n)
    out = term.copy()
    for ell in range(j):
        term *= -(j-ell)/(ell+1) * (n+1-j-ell)*(d-ell)/((w-ell)*(n-w-ell))
        out += term
    return out


def direct(n, w, p):
    # Build the sum of I-SWAP in each excitation eigenspace. No spherical polynomials here.
    arcs = [{(i+t) % n for i in range(w)} for t in range(n)]
    gram = np.zeros((w+1,n,n))
    for k in range(w+1):
        states = list(map(frozenset, itertools.combinations(range(n), k)))
        h = np.array([[k*(n-k) if x == y else -int(len(x-y) == 1)
                       for y in states] for x in states], float)
        psi = np.array([[float(x <= arc) for arc in arcs] for x in states])
        psi *= p**(k/2)*(1-p)**((w-k)/2)
        ev, vec = np.linalg.eigh(h)
        for j in range(k+1):
            projected = vec[:, np.isclose(ev, j*(n+1-j))].T @ psi
            gram[j] += projected.T @ projected
    return gram


for n,w in [(6,2),(8,3),(9,3)]:
    p = .31
    gs = direct(n,w,p)
    for j,g in enumerate(gs):
        ref = gram_sector(n,w,j)
        np.testing.assert_allclose(g[0],g[0,0]*ref,atol=1e-12)
        np.testing.assert_allclose(np.linalg.eigvalsh(g),g[0,0]*np.sort(np.fft.fft(ref).real),
                                   atol=1e-12)
    blind = np.linalg.eigvalsh(gs)[:,0].sum()
    known = np.linalg.eigvalsh(gs.sum(axis=0))[0]
    assert blind + 1e-4 < known  # Reject pooling sectors before minimization.
    print(n,w,round(blind,7),round(known,7))

n = 6*4096
for shift, target in [(0,1.125),(128,.75)]:
    w = n//3+shift
    value = w*np.fft.fft(gram_sector(n,w,2)).real.min()
    assert abs(value-target) < .08, (shift,value)
    print("scaled sector-two minimum",shift,round(value,7))

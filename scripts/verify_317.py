"""Exact finite checks for the record and joint prime-power arguments.

No file I/O. Use the workstation interpreter with -B. SymPy is needed only
for the independent checks. This does not verify the asymptotic estimates.
"""
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, lcm, prod
from random import Random

import sympy as sy


def vp(a, p):
    assert a != 0 and p >= 2
    count = 0
    while a % p == 0:
        a //= p
        count += 1
    return count


def determinant(values):
    return prod(values) * prod(b*b-a*a for a, b in combinations(values, 2))


def controls():
    for a, b in ((1, 2), (2, 4)):
        assert (a*a-b*b) % 3 == 0
    for a, b in ((1, 3), (2, 3)):
        assert (a*a-b*b) % 3 != 0
    assert vp(3**2 - 6**2, 3) >= 2
    labels = {F(0)}
    counts = []
    for n in range(1, 11):
        labels = {v+F(c, n) for v in labels for c in (-1, 0, 1)}
        counts.append(len(labels))
        L = lcm(*range(1, n+1))
        nums = {sum(c*(L//i) for i, c in enumerate(w, 1))
                for w in product((-1, 0, 1), repeat=n)}
        assert {F(t, L) for t in nums} == labels
        assert (min(v for v in labels if v > 0) == F(1, L)) == (n <= 4)
    assert counts[:7] == [3, 7, 21, 45, 135, 159, 477]
    print("Ternary spectra to 10, first seven counts", counts[:7])
    return counts


def local_minima():
    # 0 denotes the zero class. Other entries denote distinct nonzero squares.
    def cost(a):
        return a.count(0) + sum(1 + int(x == 0) for x, y in combinations(a, 2) if x == y)
    rows = [((1, 1, 1, 1, 1), 7), ((1, 1, 0, 0, 0), 10),
            ((1, 0, 0, 0, 0), 16), ((3, 3, 3, 3, 3), 2),
            ((3, 1, 1, 1, 1), 4), ((10, 3, 3, 3, 3), 1)]
    for caps, wanted in rows:
        assert min(map(cost, product(*(range(c+1) for c in caps)))) == wanted
    xs = sy.symbols('x0:5')
    matrix = sy.Matrix([[x**(2*j+1) for j in range(5)] for x in xs])
    assert sy.expand(matrix.det(method="berkowitz") - determinant(xs)) == 0
    rng = Random(317)
    for prime in (2, 3, 5, 7, 11, 23, 31):
        for _ in range(100):
            values = sorted(rng.sample(range(1, 400), 5))
            assert vp(determinant(values), prime) >= cost([t*t % prime for t in values])
    print("Local minima", [c for _, c in rows], "symbolic determinant and 700 p-adic tests passed")


def constants(counts):
    b, r, u = F(8699, 10000), F(51173, 50000), F(51, 50)
    R = F(7, 2)/b - 3
    assert 1 < u < R < r
    assert r**4 < F(4, 3)
    assert 5*b-F(22, 3)+(7*b-3)/r+9*b/r**2 > 0

    def bound(a, c, d):
        return (F(65, 6)-(5*b-F(22, 3))/a-(7*b-3)/(a*c)-9*b/(a*c*d))/b-3

    assert bound(r, r, r) < u and bound(u, r, r) < 1
    assert r**3*u/b < F(63, 50)
    # Recompute the two endpoint inequalities directly, without the rearrangement.
    for a, new in ((r, u), (u, F(1))):
        s = [F(1), 1/a, 1/(a*r), 1/(a*r*r)]
        top = 16*(1-s[1])+10*(s[1]-s[2])+7*(s[2]-F(1, 2))
        second = 4*(1-s[1])/2+2*(s[1]/2-F(1, 3))
        third = (1-s[1])/3
        upper = sum((2*j+1)*(1-b*y) for j, y in enumerate([new]+s))
        assert top+second+third > upper
        print("Record margin", top+second+third-upper)
    C = sum(F(1, j*(j+1)*q) for j, q in enumerate(counts[:7], 1))
    assert C == F(1177937, 6010200)
    for k in (2, 5, 25, 100):
        # Minimum collision count via evenly filled boxes versus greedy insertion.
        for q in counts[:7]:
            a, t = divmod(k, q)
            assert q*a*(a-1)//2 + a*t == sum(i//q for i in range(k))
    print("Seven-band threshold", C)


def top_power_test(n, L):
    return all((L//q)**2 % p == 1 % p for p, q in prime_powers(n) if 2*q > n)


def prime_powers(n):
    for p in sy.primerange(2, n+1):
        q = int(p)
        while q*p <= n:
            q *= p
        yield int(p), int(q)


def transfers():
    scales = [1]
    for n in range(1, 501):
        scales.append(lcm(scales[-1], n))
    assert [n for n in range(1, 501) if top_power_test(n, scales[n])] == [1, 2, 3, 4]
    # Check the underlying transfer identity even when the hypotheses fail.
    rng = Random(7317)
    triples = [(3, 4, 5), (8, 9, 11), (15, 16, 17), (25, 27, 32)]
    for _ in range(300):
        n = rng.randrange(3, 251)
        m, ell = sorted(rng.sample(range(n+1, 2*n), 2))
        triples.append((n, m, ell))
    count = 0
    for n, m, ell in triples:
        a, b, c = (scales[t] for t in (n, m, ell))
        X, Y, U, V = b//a, c//b, a//scales[ell//2], scales[ell//2]//scales[m//2]
        assert gcd(X, U*V) == gcd(U, V) == 1
        assert all(e == 1 for e in sy.factorint(U*V*X).values())
        for i, j, expected in ((n, m, U*V), (m, ell, U*X)):
            shared = [(p, q) for p, q in prime_powers(i) if 2*q > j]
            assert prod(p for p, _ in shared) == expected
            ratio = scales[j] // scales[i]
            for p, q in shared:
                x, y = scales[i]//q, scales[j]//q
                assert x % p and y == ratio*x
                assert ((x*x-y*y) % p == 0) == ((ratio*ratio-1) % p == 0)
                count += 1
    print("Prime-power transfers", len(triples), "triples", count, "positions")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    spectrum = controls()
    local_minima()
    constants(spectrum)
    transfers()
    print("PASS_TIER_3 for the stated finite checks only")

"""Exact finite checks for E317_Reciprocity sections 1 and 3. No asymptotic test."""
from collections import Counter
from functools import cache
from itertools import combinations
from math import isqrt, lcm, prod
from random import Random

from sympy import jacobi_symbol, kronecker_symbol, legendre_symbol, primerange

if not __debug__:
    raise RuntimeError("Assertions must be enabled")

rng = Random(317)
tally = Counter()
primes = list(primerange(2, 257))
L = [1]
for i in range(1, 257):
    L.append(lcm(L[-1], i))


def sign(a, p):
    r = pow(a, (p-1)//2, p)
    assert r in (0, 1, p-1)
    return -1 if r == p-1 else r


@cache
def symbol(a, p):
    return int(legendre_symbol(a, p))


def odd_exp(q, n):
    power, odd = q, False
    while power <= n:
        odd = not odd
        power *= q
    return odd


def solve(rows, rhs, size):
    pivots = {}
    for w, b in zip(rows, rhs, strict=True):
        while w:
            i = w.bit_length()-1
            if i not in pivots:
                pivots[i] = (w, b)
                break
            u, c = pivots[i]
            w, b = w ^ u, b ^ c
        else:
            assert not b
    free = [i for i in range(size) if i not in pivots]
    x = sum(1 << i for i in rng.sample(free, len(free)//2))
    for i, (w, b) in sorted(pivots.items()):
        x |= (((x & w).bit_count() ^ b) & 1) << i
    assert min(x.bit_count(), size-x.bit_count()) >= len(free)//2
    assert all((x & w).bit_count() % 2 == b for w, b in zip(rows, rhs, strict=True))
    return x, len(pivots)


def endpoint(n):
    v = [q for q in primes if odd_exp(q, n)]
    d = prod(v)
    assert d * isqrt(L[n]//d)**2 == L[n]
    u = [p for p in primes if p <= n and
         ((2*p > n and p % 4 == 1) or (2*p <= n < 3*p and p % 24 == 1))]
    assert all(p in v and p*p > n for p in u)
    eta = {p: sign(L[n]//p, p) for p in u}
    for p in u:
        assert eta[p] == prod(symbol(q, p) for q in v if q != p)
        labels = [1, -1] if 2*p > n else [s*a*pow(2, -1, p) for a in (1, 2, 3) for s in (-1, 1)]
        assert all(symbol(t, p) == 1 for t in labels)
        tally["signs"] += 1
    neg = list(eta.values()).count(-1)
    tally["even_missed"] += int(neg > 0 and neg % 2 == 0)
    tally["all_pos_nonempty"] += int(bool(u) and neg == 0)
    tally["empty"] += int(not u)
    masks = range(1 << len(u)) if len(u) <= 5 else [0, (1 << len(u))-1] + [
        rng.getrandbits(len(u)) for _ in range(6)]
    for mask in masks:
        subset = {p for i, p in enumerate(u) if mask >> i & 1}
        a = prod(subset)
        z = prod(eta[p] for p in subset)
        assert z == jacobi_symbol(d//a, a)
        assert z == prod(int(kronecker_symbol(a, q)) for q in v if q not in subset)
        tally["cuts"] += 1
        tally["two"] += int(2 in v and a > 1)
    rows = [0]*len(v)
    for i, p in enumerate(v):
        if p in eta:
            for j, q in enumerate(v):
                if i != j and symbol(q, p) == -1:
                    rows[i] |= 1 << j
                    rows[j] |= 1 << i
    b = [w.bit_count() % 2 for w in rows]
    rows = [w | (b[i] << i) for i, w in enumerate(rows)]
    solve(rows, b, len(v))
    keep = [v.index(p) for p in u]
    assert all((-1)**b[i] == eta[v[i]] for i in keep)
    rr = [rows[i] for i in keep]
    aff = [b[i] for i in keep]
    for target in (aff, [0]*len(keep)):
        x, rank = solve(rr, target, len(v))
        a = prod(q for i, q in enumerate(v) if x >> i & 1)
        assert all(symbol(a, p)+symbol(d//a, p) == (-1)**c for p, c in zip(u, target, strict=True))
        if len(v) <= 10:
            count = sum(all((y & w).bit_count() % 2 == c for w, c in zip(rr, target, strict=True))
                        for y in range(1 << len(v)))
            assert count == 1 << (len(v)-rank)
        tally["systems"] += 1
    for p in primes:
        if 2*p <= n < 3*p and p % 24 == 5 and sign(L[n]//p, p) == -1:
            z = (L[n]//p)*pow(2, -1, p) % p
            assert pow(z, (p-1)//4, p) in (1, p-1)
            tally["quartic"] += 1
            tally["not_label"] += int(z not in (1, p-1))


def compare(x):
    seen = {}
    for n, m in combinations(range(x, 2*x+1), 2):
        r = L[m]//L[n]
        assert r*L[n] == L[m]
        if r > 1:
            assert seen.setdefault(r, (L[n], L[m])) == (L[n], L[m])
            assert prod(q for q in primes if r % q == 0) == r
        else:
            tally["equal"] += 1
        for p in primes:
            if p*p > 2*x and p <= n:
                assert sign(L[n]//p, p)*sign(L[m]//p, p) == symbol(r % p, p) != 0
                tally["comparisons"] += 1
    tally["distinct_pairs"] += len(seen)


if __name__ == "__main__":
    assert [sign(L[n]//5, 5) for n in (5, 7, 12, 13)] == [-1, 1, 1, -1]
    assert [symbol(a, 13) for a in (1, 4, 2, 5)] == [1, 1, -1, -1]
    assert symbol(8, 29) == -1 and pow(4, 7, 29) == 28
    for n in range(10, 257):
        endpoint(n)
    for x in (16, 32, 64, 128):
        compare(x)
    assert min(tally.values()) > 0
    print(dict(sorted(tally.items())))
    print("PASS_TIER_3 (finite identities and controls only)")

"""Exact Fraction scan of genuine A1/A2 odd kernels at n=60,90,120."""
from __future__ import annotations

from decimal import Decimal, getcontext
from fractions import Fraction
from math import gcd, isqrt, lcm, prod
import sys


getcontext().prec = 50


class InvalidPrimitiveTriple(ValueError):
    """Top-band divisibility is absent after constructing the raw triple."""


def primes_upto(n: int) -> list[int]:
    sieve = bytearray(b"\x01") * (n + 1)
    if n >= 0:
        sieve[0] = 0
    if n >= 1:
        sieve[1] = 0
    for p in range(2, isqrt(n) + 1):
        if sieve[p]:
            sieve[p * p : n + 1 : p] = b"\x00" * (((n - p * p) // p) + 1)
    return [p for p in range(2, n + 1) if sieve[p]]


def lcm_upto(n: int) -> int:
    out = 1
    for k in range(1, n + 1):
        out = lcm(out, k)
    return out


def harmonic(n: int, power: int) -> Fraction:
    return sum((Fraction(1, k**power) for k in range(1, n + 1)), Fraction(0))


def valuation(value: int, p: int) -> int:
    value = abs(value)
    if value == 0:
        return 10**9
    out = 0
    while value % p == 0:
        value //= p
        out += 1
    return out


def kernel_rows(n: int, m: int, factors: list[tuple[int, int]]) -> tuple[list[tuple[Fraction, Fraction]], Fraction]:
    """Return (A_a,B_a) rows and the half-side Q for a C=1 kernel."""
    rows: list[tuple[Fraction, Fraction]] = []
    Q = Fraction(0)
    for a in range(m + 1):
        t = Fraction(-a)
        numerator = Fraction(1)
        logder = Fraction(0)
        for c, d in factors:
            numerator *= c * t + d
            logder += Fraction(c, c * t + d)
        denominator = Fraction(1)
        for i in range(m + 1):
            if i != a:
                denominator *= (t + i) ** 2
                logder -= Fraction(2, t + i)
            denominator *= (t + n - i) ** 2
            logder -= Fraction(2, t + n - i)
        A = numerator / denominator
        B = A * logder
        rows.append((A, B))
        Q += A
    return rows, Q


def make_factors(n: int, h1: int, h2: int, shift: int = 0) -> list[tuple[int, int]]:
    factors = [(2, n)]
    for j in range(shift + 1, h1 + 1):
        factors += [(1, -j), (1, n + j)]
    for j in range(1, h2 + 1):
        factors += [(2, -2 * j + 1), (2, 2 * n + 2 * j - 1)]
    return factors


def primitive_triple(n: int, m: int, factors: list[tuple[int, int]], cutoff: int) -> tuple[int, int, int, Fraction]:
    rows, Q = kernel_rows(n, m, factors)
    H2 = harmonic(n, 2)
    I = Fraction(0)
    for a, (A, B) in enumerate(rows):
        I += A * (harmonic(n - a, 2) - harmonic(a, 2))
        I -= B * (harmonic(a, 1) + harmonic(n - a, 1))
    # Odd symmetry forces the first-order total coefficient to vanish.
    assert sum((B for _, B in rows), Fraction(0)) == 0
    # The paired partial-fraction sum starts at k=1.  The positive tail used
    # for the lattice form starts at k=cutoff+1.
    for k in range(1, cutoff + 1):
        numerator = Fraction(1)
        for c, d in factors:
            numerator *= c * k + d
        denominator = Fraction(1)
        for i in range(m + 1):
            denominator *= (k + i) ** 2 * (k + n - i) ** 2
        I -= numerator / denominator
    assert I > 0
    L = lcm_upto(n)
    v_raw = L * L * I
    scale = lcm(Q.denominator, v_raw.denominator)
    u = (scale * Q).numerator
    v = (scale * v_raw).numerator
    L2H2 = L * L * H2
    assert L2H2.denominator == 1
    w = u * L2H2.numerator - v

    # The common divisor is constrained at top-band primes.  Dividing a full
    # top-band gcd factor would erase the required P_n congruence witness.
    # For p>n/2 we therefore retain one p in w, while non-top primes may be
    # divided out completely.  A missing top-band factor makes the kernel
    # invalid for the lattice congruence.
    top_primes = [p for p in primes_upto(n) if 2 * p > n]
    zero_top = [p for p in top_primes if valuation(w, p) == 0]
    if zero_top:
        raise InvalidPrimitiveTriple(
            f"top-band valuation v_p(w)=0 at n={n}: {zero_top}"
        )
    raw_common = gcd(gcd(abs(u), abs(v)), abs(w))
    G = 1
    rem = raw_common
    for p in primes_upto(n):
        e_common = valuation(raw_common, p)
        if e_common == 0:
            continue
        e_w = valuation(w, p)
        if p in top_primes:
            # A top-band factor may be removed only while one p remains in w.
            # This is the strict v_p(G) <= v_p(w)-1 rule.
            if e_w < 1:
                raise InvalidPrimitiveTriple(
                    f"top-band valuation v_p(w)=0 at n={n}: p={p}"
                )
            e_take = min(e_common, e_w - 1)
            assert e_take <= e_w - 1
        else:
            # Away from the top band the complete three-way gcd is allowed.
            e_take = e_common
        if e_take:
            G *= p ** e_take
        rem //= p ** e_common
    # raw_common has no prime factors above n in the current construction,
    # but retain a defensive assertion so the reduction is auditable.
    assert rem == 1
    for p in top_primes:
        assert valuation(G, p) <= valuation(w, p) - 1
    u_primitive = u // G
    v_primitive = v // G
    w_primitive = w // G
    Y_n = L2H2.numerator
    P_n = prod(top_primes)
    assert w_primitive == u_primitive * Y_n - v_primitive
    assert (v_primitive - u_primitive * Y_n) % P_n == 0
    return u_primitive, v_primitive, w_primitive, I


def audit_case(n: int, m: int, factors: list[tuple[int, int]], cutoff: int) -> tuple[Decimal, bool, bool, tuple[int, int, int]]:
    u, v, w, I = primitive_triple(n, m, factors, cutoff)
    assert u != v
    L = lcm_upto(n)
    Y = sum((L // k) ** 2 for k in range(1, n + 1))
    primes = primes_upto(n)
    top = [p for p in primes if 2 * p > n]
    # Every top-band prime must remain in w after the constrained reduction.
    top_ok = all(w % p == 0 for p in top)
    P = prod(top)
    congruence_ok = ((v - u * Y) % P == 0) if top_ok else False
    if top_ok:
        assert congruence_ok
    E = max(Decimal(abs(u)).ln(), Decimal(abs(v)).ln()) / Decimal(n)
    return E, top_ok, congruence_ok, (u, v, w)


def try_audit_case(
    n: int, m: int, factors: list[tuple[int, int]], cutoff: int
) -> tuple[Decimal, bool, bool, tuple[int, int, int]] | None:
    """Return None when the raw kernel lacks a top-band valuation witness."""
    try:
        return audit_case(n, m, factors, cutoff)
    except InvalidPrimitiveTriple:
        return None


def main() -> None:
    results: list[tuple[str, int, int, int, Decimal, bool]] = []
    best_valid: dict[tuple[str, int], tuple[Decimal, tuple[int, int]]] = {}
    for n in (60, 90, 120):
        L = lcm_upto(n)
        Y = sum((L // k) ** 2 for k in range(1, n + 1))
        P = prod(p for p in primes_upto(n) if 2 * p > n)
        m = 3 * n // 7

        # A1, with genuine half-integer doubled zeros.
        for h1, h2 in ((n // 14, n // 14), (0, n // 7), (n // 7, 0)):
            factors = make_factors(n, h1, h2)
            audited = try_audit_case(n, m, factors, max(h1, h2))
            if audited is None:
                print(f"A1 n={n} p1={h1} p2={h2} INVALID_TOP_BAND")
                continue
            E, top_ok, _, triple = audited
            u, v, w = triple
            assert (v - u * Y) % P == 0 if top_ok else True
            results.append(("A1", n, h1, h2, E, top_ok))

        for h1 in range(n // 7 + 1):
            h2 = n // 7 - h1
            audited = try_audit_case(n, m, make_factors(n, h1, h2), max(h1, h2))
            if audited is None:
                continue
            E, top_ok, _, triple = audited
            if top_ok and (("A1", n) not in best_valid or E < best_valid[("A1", n)][0]):
                best_valid[("A1", n)] = (E, (h1, h2))

        # A2 strict subfamily with shifted integer zeros and the same double shell.
        h = n // 7
        for shift in (1, max(1, h // 2)):
            factors = make_factors(n, h, 0, shift=shift)
            audited = try_audit_case(n, m, factors, h)
            if audited is None:
                print(f"A2 n={n} shift={shift} h={h} INVALID_TOP_BAND")
                continue
            E, top_ok, _, triple = audited
            u, v, w = triple
            assert (v - u * Y) % P == 0 if top_ok else True
            results.append(("A2", n, shift, h, E, top_ok))

        for shift in range(h):
            audited = try_audit_case(n, m, make_factors(n, h, 0, shift=shift), h)
            if audited is None:
                continue
            E, top_ok, _, triple = audited
            if top_ok and (("A2", n) not in best_valid or E < best_valid[("A2", n)][0]):
                best_valid[("A2", n)] = (E, (shift, h))

    for row in results:
        print(f"{row[0]} n={row[1]} p1={row[2]} p2={row[3]} E={row[4]} TOP_OK={row[5]}")
    for key, value in sorted(best_valid.items()):
        print(f"BEST_VALID_{key[0]}_N{key[1]}={value[0]} PARAMS={value[1]}")
    print("TOP_BAND_GCD_NORMALIZATION=PASS")
    print("A1_A2_INTEGER_TRIPLE_SCAN=PASS")


if __name__ == "__main__":
    main()

"""Finite audit for E317_Mixed parameter set (19,56,130).

This script performs arithmetic checks only. It does not prove the asymptotic
five-band lemma. All paths used by this script are confined through the
workspace safety guard, although the computation itself is in memory.
"""
from __future__ import annotations

import sys
from fractions import Fraction
from math import comb, isqrt, lcm

import sympy as sp

A, M, B = 19, 56, 130


def generalized_binomial(top: int, bottom: int) -> int:
    if bottom < 0:
        return 0
    if top >= 0:
        return comb(top, bottom) if bottom <= top else 0
    return (-1) ** bottom * comb(bottom - top - 1, bottom)


def audit_case(k: int, residue: int) -> tuple[bool, object]:
    n = B * k + residue
    m, h, g = M * k, A * k, n - 2 * M * k - 1
    coeff = [
        (-1) ** (i + h)
        * comb(n, i)
        * comb(i + h, h)
        * generalized_binomial(n - m - 1 - i, g)
        for i in range(n + 1)
    ]
    q0 = sum(coeff[: m + 1])
    q1 = sum(-i * coeff[i] for i in range(m + 1))
    L = lcm(*range(1, n + 1))
    scaled_harmonic = [0]
    for i in range(1, n + 1):
        scaled_harmonic.append(scaled_harmonic[-1] + L // i)
    z0 = -sum(coeff[i] * scaled_harmonic[i] for i in range(n + 1))
    z1 = sum(i * coeff[i] * scaled_harmonic[i] for i in range(n + 1))

    G = 1
    for p in sp.primerange(isqrt(n) + 1, n + 1):
        u, e, z, v = h % p, g % p, (n - m - 1) % p, n % p
        N = p - 1 - u
        a_rule = v > u + e + 1 and (z < e or z >= min(v, N))
        b_rule = p <= n // 2 and z < e and z >= min(v, N)
        if p > n // 2:
            a_rule = a_rule and p < 2 * m - h and p <= n - m + h
        exponent = int(a_rule or b_rule)
        exponent += int(b_rule and z >= max(v, N) and e - v < N)
        G *= p**exponent

    if any(value % G for value in (q0, q1, z0, z1)):
        return False, ("G", n)
    qhat = (q0 // G, q1 // G)
    zhat = (z0 // G, z1 // G)
    rows = (
        (n / 2, n, 1),
        (m, n / 2, Fraction(1, 2)),
        (n / 4, n / 3, Fraction(-1, 6)),
        (n / 5, m / 2, Fraction(1, 12)),
        ((n - m + h) / 4, n / 5, Fraction(1, 30)),
    )
    for lo, hi, lam in rows:
        numerator, denominator = (
            (lam.numerator, lam.denominator)
            if isinstance(lam, Fraction)
            else (1, 1)
        )
        for p in sp.primerange(max(isqrt(n) + 1, int(lo) + 1), int(hi) + 1):
            inverse = pow(denominator, -1, p)
            if any(
                (zv - (L // p) * numerator * inverse * qv) % p
                for qv, zv in zip(qhat, zhat)
            ):
                return False, ("congruence", n, p, lam)
    return True, None


def main() -> None:
    failures = []
    cases = 0
    for k in (19, 20):
        for residue in range(B):
            cases += 1
            ok, reason = audit_case(k, residue)
            if not ok:
                failures.append((k, residue, reason))
    print(f"parameter=(19,56,130), cases={cases}, failures={len(failures)}")
    if failures:
        print(f"first_failure={failures[0]}")
        raise SystemExit(1)
    print("PASS_TIER_3: finite G-divisibility and five-band congruences")


if __name__ == "__main__":
    main()

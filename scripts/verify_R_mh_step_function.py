"""Exact diagnostic for the top-band valuation step pattern of R_{m,h}.

The script deliberately distinguishes a proved finite statement from a
conjectural continuum step function.  It uses only integers/Fractions for
the arithmetic.  Decimal is used only to print normalized logarithms.
"""
from __future__ import annotations

from decimal import Decimal, getcontext
from fractions import Fraction
from math import gcd, isqrt, prod
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_R_mh_kernel import harmonic, lcm_upto, local_coefficients

getcontext().prec = 50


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


def valuation(value: int, p: int) -> int:
    value = abs(value)
    if value == 0:
        return 10**9
    out = 0
    while value % p == 0:
        value //= p
        out += 1
    return out


def case_data(n: int, m: int, h: int) -> tuple[int, int, int, int, int, dict[int, int], dict[int, tuple[int, int, int]]]:
    """Return Q, L2P, L2I and exact capped top valuations."""
    rows = [local_coefficients(n, m, h, a) for a in range(m + 1)]
    Q = sum(A.numerator for A, _ in rows)
    P = Fraction(0)
    for a, (A, B) in enumerate(rows):
        tail2 = sum((Fraction(1, j * j) for j in range(n - a + 1, n + 1)), Fraction(0))
        tail1 = sum((Fraction(1, j) for j in range(n - a + 1, n + 1)), Fraction(0))
        P += A * (harmonic(a, 2) + tail2) + B * (harmonic(a) - tail1)
    L = lcm_upto(n)
    I = Q * harmonic(n, 2) - P
    L2P = (L * L * P).numerator
    L2I = (L * L * I).numerator
    assert (L * L * P).denominator == 1
    assert (L * L * I).denominator == 1
    assert I > 0
    top = [p for p in primes_upto(n) if 2 * p > n]
    capped: dict[int, int] = {}
    raw: dict[int, tuple[int, int, int]] = {}
    for p in top:
        vq, vi, vp = valuation(Q, p), valuation(L2I, p), valuation(L2P, p)
        raw[p] = (vq, vi, vp)
        # The +1 top-band retention condition is built in here.
        capped[p] = min(vq, vi, max(0, vp - 1))
    return Q, L2P, L2I, L, I.numerator, capped, raw


def full_gcd_log(n: int, Q: int, L2I: int, L2P: int, capped_top: dict[int, int]) -> tuple[int, Decimal, Decimal]:
    ps = primes_upto(n)
    common = gcd(abs(Q), abs(L2I))
    G = 1
    for p in ps:
        e = min(valuation(common, p), capped_top.get(p, valuation(common, p)))
        G *= p**e
    assert Q % G == 0 and L2I % G == 0
    return G, Decimal(abs(Q) // G).ln() / Decimal(n), Decimal(abs(L2I) // G).ln() / Decimal(n)


def check_small_solutions() -> None:
    # These are the known positive controls and are outside the asymptotic
    # kernel range n >= 6.
    assert sum((0, 1, -1)[k - 1] * (6 // k) for k in range(1, 4)) == 1
    assert sum((-1, 1, 1, 1)[k - 1] * (12 // k) for k in range(1, 5)) == 1


def main() -> None:
    check_small_solutions()
    print("SMALL_N_PROTECTION=PASS")
    print("TOP_STEP_CANDIDATE: theta=3/7, phi=1/7, c0(p/n)=2 if 7p<=5n else 1")
    total_anomalies = 0
    for n in (70, 105, 140, 168, 175, 210):
        m, h = 3 * n // 7, n // 7
        Q, L2P, L2I, _, _, capped, raw = case_data(n, m, h)
        G, eq, ev = full_gcd_log(n, Q, L2I, L2P, capped)
        anomalies = []
        for p, c in capped.items():
            c0 = 2 if 7 * p <= 5 * n else 1
            if c != c0:
                anomalies.append((p, c, c0, raw[p]))
        total_anomalies += len(anomalies)
        print(f"n={n} logG/n={(Decimal(G).ln()/Decimal(n))} logQ/G={eq} logL2I/G={ev}")
        print(f"  TOP_COUNT={len(capped)} ANOMALIES={anomalies}")
        # A compact exact table is enough to reproduce the interval pattern.
        print("  TOP_TABLE=" + ",".join(f"{p}:{c}" for p, c in sorted(capped.items())))
    # n=168 gives an explicit p-adic spike: it is inside the same proposed
    # interval as c0=2 but has c=3.  Therefore the interval rule is not an
    # exact theorem without an additional cancellation analysis.
    assert total_anomalies >= 1
    print("FINITE_STEP_RULE=REFUTED_BY_EXACT_SPIKE")
    print("ZERO_FLOAT_CORE=PASS")


if __name__ == "__main__":
    main()

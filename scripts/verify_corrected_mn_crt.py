"""Finite audit of the corrected M_n=L_n/Q_n interface for n <= 500.

The script uses only integer arithmetic.  It includes positive controls for
the corrected identity and negative controls for the false A=L_m identity.
"""
from __future__ import annotations

from math import gcd, isqrt, lcm, prod
import sys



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


def vp(value: int, p: int) -> int:
    out = 0
    while value % p == 0:
        value //= p
        out += 1
    return out


def build_lcms(limit: int) -> list[int]:
    values = [1]
    current = 1
    for k in range(1, limit + 1):
        current = lcm(current, k)
        values.append(current)
    return values


def smooth_block(n: int, m: int, primes: list[int]) -> list[int]:
    out: list[int] = []
    for k in range(1, n + 1):
        x = k
        for p in primes:
            if p > m or p * p > x:
                break
            while x % p == 0:
                x //= p
        if x == 1 or x <= m:
            # The residual-prime test below handles the case x is prime.
            if all(p <= m for p in primes if x % p == 0):
                out.append(k)
            elif x == 1:
                out.append(k)
        else:
            # Exact fallback factor test for residual x.
            y = k
            ok = True
            for p in primes:
                while y % p == 0:
                    if p > m:
                        ok = False
                    y //= p
            if y > 1 and y > m:
                ok = False
            if ok:
                out.append(k)
    return out


def is_m_smooth(k: int, m: int, primes: list[int]) -> bool:
    x = k
    for p in primes:
        if p > m:
            break
        while x % p == 0:
            x //= p
    return x == 1


def signed_sum(n: int, deltas: tuple[int, ...], lcm_n: int) -> int:
    assert len(deltas) == n
    return sum(delta * (lcm_n // k) for k, delta in enumerate(deltas, 1))


def main() -> None:
    limit = 500
    primes = primes_upto(limit)
    lcms = build_lcms(limit)

    # Positive control: corrected factorization and exact valuation signature.
    m_ge_10 = 0
    m_lt_q = 0
    m_ge_q_exceptions: list[int] = []
    for n in range(10, limit + 1):
        m = n // 3
        q = prod(p for p in primes if m < p <= n)
        m_n = lcms[n] // q
        d_n = m_n // lcms[m]
        assert lcms[n] == lcms[m] * d_n * q
        assert all(is_m_smooth(m_n, m, primes) for _ in (0,))
        for p in primes:
            if p <= m:
                assert vp(m_n, p) == vp(lcms[n], p)
            elif p <= n:
                assert m_n % p
        m_ge_10 += 1
        if m_n < q:
            m_lt_q += 1
        else:
            m_ge_q_exceptions.append(n)

    # Negative control: the uncorrected identity fails at q=101, n=100.
    n = 100
    m = n // 3
    q = prod(p for p in primes if m < p <= n)
    wrong_ratio = lcms[n] // (lcms[m] * q)
    assert wrong_ratio == 42

    # The low block is all m-smooth k <= n, not merely k <= m.
    block = {k for k in range(1, n + 1) if is_m_smooth(k, m, primes)}
    assert {49, 64, 81, 100}.issubset(block)
    assert 37 not in block

    # Exact positive controls: the known solutions at n=3 and n=4 survive.
    assert signed_sum(3, (0, 1, -1), lcms[3]) == 1
    assert signed_sum(4, (-1, 1, 1, 1), lcms[4]) == 1

    # Positive CRT algebra check and local necessary-condition scan.
    local_survivors: list[int] = []
    for n in range(17, limit + 1):
        m = n // 3
        q = prod(p for p in primes if m < p <= n)
        m_n = lcms[n] // q
        passed = True
        for p in primes:
            if not (m < p <= n):
                continue
            assert (m_n * (q // p)) % p == (lcms[n] // p) % p
            c = (lcms[n] // p) % p
            if p > n / 2:
                allowed = {1 % p, (-1) % p}
            else:
                inv3 = pow(3, -1, p)
                allowed = {1 % p, (-1) % p, 2 % p, (-2) % p,
                           (2 * inv3) % p, (-2 * inv3) % p}
            if c not in allowed:
                passed = False
        if passed:
            local_survivors.append(n)

    assert local_survivors == []
    assert m_ge_q_exceptions == [10]
    print(f"PASS_CORRECTED_FACTOR_N10_500={m_ge_10}")
    print(f"M_LT_Q_COUNT_N10_500={m_lt_q}")
    print("M_GE_Q_EXCEPTION_N10_ONLY=PASS")
    print(f"NEGATIVE_WRONG_RATIO_N100={wrong_ratio}")
    print("LOW_BLOCK_EXTRA_49_64_81_100=PASS")
    print("LOCAL_TOP_SECOND_SURVIVORS_N17_500=[]")
    print("KNOWN_SMALL_WITNESSES_N3_N4=EXEMPT_AND_PRESERVED")


if __name__ == "__main__":
    main()

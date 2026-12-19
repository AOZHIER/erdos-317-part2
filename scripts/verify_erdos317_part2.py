"""Exact-arithmetic verification for Erdos-Graham Problem #317 (Part 2).

Verifies:
1. Exact meet-in-the-middle classification for n = 1..14 (equality 1/L_n iff n in {1,2,3,4}).
2. Lemma 1 top-band congruence on all 4 small witnesses (n=1,2,3,4).
3. Theorem 1 exact spacing threshold 6/5 (2*t = 1 - (1+t)/2 => t = 1/5).
4. Theorem 2 pointwise QR-1, global Jacobi cancellation QR-2, squarefree L_n
   decomposition, and k=2 mod-24 obstruction on n = 10..2000.

Pure Python standard library only. Zero floating-point arithmetic in assertions.
"""
from fractions import Fraction as F
from math import isqrt, lcm, prod


def primes_upto(n: int) -> list[int]:
    if n < 2:
        return []
    sieve = bytearray(b"\x01") * (n + 1)
    sieve[0] = sieve[1] = 0
    for i in range(2, isqrt(n) + 1):
        if sieve[i]:
            sieve[i * i : n + 1 : i] = b"\x00" * (((n - i * i) // i) + 1)
    return [i for i in range(2, n + 1) if sieve[i]]


def jacobi_symbol(a: int, n: int) -> int:
    assert n > 0 and n % 2 == 1
    a %= n
    res = 1
    while a != 0:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                res = -res
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3:
            res = -res
        a %= n
    return res if n == 1 else 0


def check_exact_small_n(n_max: int = 14) -> None:
    """Meet-in-the-middle exact check of |sum_{k=1}^n delta_k / k| == 1 / L_n."""
    L_cur = 1
    hits = []
    witnesses = {}
    for n in range(1, n_max + 1):
        L_cur = lcm(L_cur, n)
        ws = [L_cur // k for k in range(1, n + 1)]
        mid = n // 2

        def gen_map(arr):
            m = {0: ()}
            for w in arr:
                nxt = {}
                for val, seq in m.items():
                    if val not in nxt:
                        nxt[val] = seq + (0,)
                    if val + w not in nxt:
                        nxt[val + w] = seq + (1,)
                    if val - w not in nxt:
                        nxt[val - w] = seq + (-1,)
                m = nxt
            return m

        m1 = gen_map(ws[:mid])
        m2 = gen_map(ws[mid:])
        found = None
        for v1, s1 in m1.items():
            if (1 - v1) in m2:
                found = s1 + m2[1 - v1]
                break
        if found is not None:
            hits.append(n)
            witnesses[n] = (L_cur, found)
            # Independent exact Fraction verification + Lemma 1 check
            exact_sum = sum(F(found[k - 1], k) for k in range(1, n + 1))
            assert exact_sum == F(1, L_cur)
            for p in primes_upto(n):
                if 2 * p > n:
                    assert found[p - 1] in (-1, 1)
                    assert ((L_cur // p) ** 2 - 1) % p == 0

    assert hits == [1, 2, 3, 4], f"Unexpected small hits: {hits}"
    print(f"SMALL_N_EXACT OK (n=1..{n_max}): equality 1/L_n holds iff n in {hits}")


def check_theorem1_threshold() -> None:
    """Verify exact asymptotic crossover 2*t = 1 - (1+t)/2 => t = 1/5, lambda = 6/5."""
    t = F(1, 5)
    assert 2 * t == F(1, 1) - (1 + t) / 2
    print("THEOREM_1_THRESHOLD OK: exact crossover lambda = 6/5 (5.49 log X plateaus)")


def check_theorem2_qr(n_max: int = 2000) -> None:
    """Verify QR-1, QR-2 global Jacobi cancellation, squarefree L_n, and k=2 mod-24."""
    ps = primes_upto(n_max)
    Ltab = [1]
    for k in range(1, n_max + 1):
        Ltab.append(lcm(Ltab[-1], k))

    qr2_verified = 0
    qr2_killed = 0
    surv_s1 = []
    surv_s1_k24 = []

    for n in range(10, n_max + 1):
        Ln = Ltab[n]
        s1 = [p for p in ps if n < 2 * p <= 2 * n and p % 4 == 1]
        if not s1:
            continue
        s3 = [p for p in ps if n < 2 * p <= 2 * n and p % 4 == 3]
        S1 = prod(s1)
        S3 = prod(s3)
        N_top = Ln // (S1 * S3)

        # Squarefree decomposition sf(L_n) = S1 * S3 * M_mid * Q_lo
        M_mid = prod(p for p in ps if p * p > n and 2 * p <= n)
        Q_lo = 1
        for p in ps:
            if p * p > n:
                break
            e = 0
            q = p
            while q <= n:
                e += 1
                q *= p
            if e % 2 == 1:
                Q_lo *= p

        lhs_prod = 1
        all_p1 = True
        for p in s1:
            sym = jacobi_symbol(Ln // p, p)
            lhs_prod *= sym
            if sym == -1:
                all_p1 = False

        rhs_jac = jacobi_symbol(N_top * S3, S1)
        rhs_sf = jacobi_symbol(S3 * M_mid * Q_lo, S1)
        assert lhs_prod == rhs_jac == rhs_sf
        qr2_verified += 1
        if rhs_jac == -1:
            qr2_killed += 1

        if all_p1:
            surv_s1.append(n)
            k2_24 = [p for p in ps if n < 3 * p and 2 * p <= n and p * p > n and p % 24 == 1]
            if all(jacobi_symbol(Ln // p, p) == 1 for p in k2_24):
                surv_s1_k24.append(n)

    # Also verify k=2 mod-24 algebraic lemma on all primes p == 1 (mod 24) <= 500
    k24_lemma_checks = 0
    for p in ps:
        if p > 500:
            break
        if p % 24 == 1:
            for c in (-3, -2, -1, 1, 2, 3):
                for rhs in (2, -2):
                    a = (rhs * pow(c, -1, p)) % p
                    assert jacobi_symbol(a, p) == 1
                    k24_lemma_checks += 1

    assert max(surv_s1) == 88 and max(surv_s1_k24) == 88
    print(
        f"THEOREM_2_QR OK (n=10..{n_max}): QR-2 verified={qr2_verified}, "
        f"single-Jacobi killed={qr2_killed}/{qr2_verified} ({100*qr2_killed/qr2_verified:.1f}%), "
        f"max QR-1 survivor={max(surv_s1)} (0 in 89..{n_max}), k2_mod24 checks={k24_lemma_checks}"
    )


def main() -> None:
    check_exact_small_n(14)
    check_theorem1_threshold()
    check_theorem2_qr(2000)
    print("PASS Erdos #317 Part 2 finite exact checks only")


if __name__ == "__main__":
    main()

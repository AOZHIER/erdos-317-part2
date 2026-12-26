from __future__ import annotations
import argparse, sys
from decimal import Decimal, getcontext
from math import prod
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import verify_generalized_kernels as vg
from sympy import Matrix
from sympy.matrices.normalforms import hermite_normal_form
getcontext().prec = 80

def log_ratio(x: int, n: int) -> Decimal:
    return Decimal("-Infinity") if x == 0 else Decimal(abs(x)).ln() / Decimal(n)

def audit_generator(n: int, m: int, h1: int, h2: int, shift: int):
    factors = vg.make_factors(n, h1, h2, shift)
    E, top_ok, congruence_ok, triple = vg.audit_case(n, m, factors, max(h1, h2))
    if not top_ok or not congruence_ok:
        raise AssertionError("generator failed top-band audit")
    u, v, w = triple
    L = vg.lcm_upto(n)
    Y = sum((L // k) ** 2 for k in range(1, n + 1))
    top = [p for p in vg.primes_upto(n) if 2 * p > n]
    P = prod(top)
    assert all(w % p == 0 for p in top)
    assert (v - u * Y) % P == 0
    assert u != v
    return (u, v, w, (m, h1, h2, shift), E)

def scan(n: int, step: int | None = None):
    step = step or max(1, n // 30)
    rows = []
    seen: set[tuple[int, int]] = set()
    for m in range(max(2, n // 10), 3 * n // 7 + 1, step):
        for h1 in range(0, min(2 * m, n // 3) + 1, step):
            for h2 in range(0, min(2 * m, n // 3) + 1, step):
                if h1 + 2 * h2 > 2 * m:
                    continue
                for shift in (0, max(0, h1 // 3), max(0, 2 * h1 // 3)):
                    if h1 and shift >= h1:
                        continue
                    try:
                        row = audit_generator(n, m, h1, h2, shift)
                    except (AssertionError, ValueError, ZeroDivisionError):
                        continue
                    if row[:2] in seen:
                        continue
                    seen.add(row[:2]); rows.append(row)
    if len(rows) < 2:
        raise RuntimeError(f"n={n}: fewer than two top-valid generators")
    H = hermite_normal_form(Matrix([[r[0] for r in rows], [r[1] for r in rows]]))
    assert H.rows == 2 and H.cols == 2
    L = vg.lcm_upto(n); Y = sum((L // k) ** 2 for k in range(1, n + 1))
    P = prod(p for p in vg.primes_upto(n) if 2 * p > n)
    det = abs(int(H.det()))
    assert det == P
    basis = []
    for j in range(H.cols):
        u, v = int(H[0, j]), int(H[1, j]); w = u * Y - v
        assert (v - u * Y) % P == 0
        assert all(w % p == 0 for p in vg.primes_upto(n) if 2 * p > n)
        basis.append((u, v, w, log_ratio(u, n), log_ratio(v, n)))
    return rows, H, basis, min(basis, key=lambda z: max(z[3], z[4]))

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--n", nargs="*", type=int, default=[60,90,120,150]); args = ap.parse_args()
    for n in args.n:
        if n in (3, 4):
            print(f"N={n} PROTECTED_SMALL_TRUE_SOLUTION=SKIP")
            continue
        rows, H, basis, best = scan(n)
        print(f"N={n} GENERATORS={len(rows)}")
        print(f"HNF={H.tolist()} DET_EQUALS_P=PASS")
        for j, (u,v,w,eu,ev) in enumerate(basis):
            print(f"BASIS_{j} u={u} v={v} logu_over_n={eu} logv_over_n={ev} TOP_RESERVE=PASS MOD_P=PASS")
        print(f"BEST_MAX_LOG_OVER_N={max(best[3],best[4])}")

if __name__ == "__main__": main()

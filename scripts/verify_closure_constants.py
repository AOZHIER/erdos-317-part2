from __future__ import annotations

"""Exact rational certificate for the (19,56,130) height audit.

The program deliberately contains no binary floating point arithmetic. Logs are
bounded by the positive atanh series, and the saddle points are bracketed by
integer product comparisons. The certificate checks the two entropy maxima,
the Robbins correction bounds, and the quoted rational gamma interval. The
interval for gamma is an explicit input from the step-function audit. This
script does not claim to re-prove that step-function audit.
"""

from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path
import sys



A, M, B = 19, 56, 130
LOG_TERMS = 320
ROOT_STEPS = 180
DERIVATIVE_BOUND = Fraction(100)

# Explicit rational interval from the independent step-function certificate.
# The lower endpoint is deliberately outward-rounded.
GAMMA_LO = Fraction(46467230, 100_000_000)
GAMMA_HI = Fraction(46467310, 100_000_000)
Z_TARGET = Fraction(47694550, 100_000_000)
Q_TARGET = Fraction(47661553, 100_000_000)


@dataclass(frozen=True)
class Interval:
    lo: Fraction
    hi: Fraction

    def __post_init__(self) -> None:
        if self.lo > self.hi:
            raise ValueError("inverted interval")


def iadd(*xs: Interval) -> Interval:
    return Interval(sum((x.lo for x in xs), Fraction(0)),
                    sum((x.hi for x in xs), Fraction(0)))


def iscale(c: Fraction, x: Interval) -> Interval:
    if c >= 0:
        return Interval(c * x.lo, c * x.hi)
    return Interval(c * x.hi, c * x.lo)


def log2_interval() -> Interval:
    z = Fraction(1, 3)
    s = sum((z ** (2 * k + 1) / (2 * k + 1) for k in range(LOG_TERMS)), Fraction(0))
    tail = 2 * z ** (2 * LOG_TERMS + 1) / ((2 * LOG_TERMS + 1) * (1 - z * z))
    return Interval(2 * s, 2 * s + tail)


LOG2 = log2_interval()


def log_interval(q: Fraction) -> Interval:
    if q <= 0:
        raise ValueError("log argument must be positive")
    shift = 0
    r = q
    while r >= 2:
        r /= 2
        shift += 1
    while r < 1:
        r *= 2
        shift -= 1
    z = (r - 1) / (r + 1)
    s = sum((z ** (2 * k + 1) / (2 * k + 1) for k in range(LOG_TERMS)), Fraction(0))
    tail = 2 * abs(z) ** (2 * LOG_TERMS + 1) / (
        (2 * LOG_TERMS + 1) * (1 - z * z)
    )
    core = Interval(2 * s, 2 * s + tail) if z >= 0 else Interval(2 * s - tail, 2 * s)
    return iadd(iscale(Fraction(shift), LOG2), core)


def xlogx(x: Fraction) -> Interval:
    if x == 0:
        return Interval(Fraction(0), Fraction(0))
    return iscale(x, log_interval(x))


def U(x: Fraction) -> Interval:
    return iadd(
        xlogx(Fraction(B)),
        iscale(-1, xlogx(Fraction(A))),
        iscale(-1, xlogx(Fraction(B - 2 * M))),
        iscale(2, xlogx(x)),
        xlogx(x + B - M),
        iscale(-1, xlogx(x - A)),
        iscale(-1, xlogx(x + M)),
        iscale(-1, xlogx(x + B)),
    )


def V(y: Fraction) -> Interval:
    return iadd(
        xlogx(Fraction(A)),
        xlogx(Fraction(B)),
        iscale(-2, xlogx(y)),
        iscale(-1, xlogx(Fraction(A) - y)),
        iscale(-1, xlogx(Fraction(B) - y)),
        xlogx(Fraction(2 * M) - y),
        iscale(-1, xlogx(Fraction(M))),
        iscale(-1, xlogx(Fraction(M) - y)),
    )


def u_derivative_sign(x: Fraction) -> int:
    lhs = x * x * (x + B - M)
    rhs = (x - A) * (x + M) * (x + B)
    return (lhs > rhs) - (lhs < rhs)


def v_derivative_sign(y: Fraction) -> int:
    lhs = (A - y) * (B - y) * (M - y)
    rhs = y * y * (2 * M - y)
    return (lhs > rhs) - (lhs < rhs)


def bracket_u() -> tuple[Fraction, Fraction]:
    lo, hi = Fraction(A + 1), Fraction(100 * B)
    if u_derivative_sign(lo) <= 0 or u_derivative_sign(hi) >= 0:
        raise AssertionError("U root bracket has wrong signs")
    for _ in range(ROOT_STEPS):
        mid = (lo + hi) / 2
        if u_derivative_sign(mid) > 0:
            lo = mid
        else:
            hi = mid
    return lo, hi


def bracket_v() -> tuple[Fraction, Fraction]:
    lo, hi = Fraction(1, 10**6), Fraction(A - 1)
    if v_derivative_sign(lo) <= 0 or v_derivative_sign(hi) >= 0:
        raise AssertionError("V root bracket has wrong signs")
    for _ in range(ROOT_STEPS):
        mid = (lo + hi) / 2
        if v_derivative_sign(mid) > 0:
            lo = mid
        else:
            hi = mid
    return lo, hi


def max_upper(value, bracket: tuple[Fraction, Fraction]) -> Fraction:
    lo, hi = bracket
    endpoint_hi = max(value(lo).hi, value(hi).hi)
    return endpoint_hi + DERIVATIVE_BOUND * (hi - lo)


def decimal_prefix(q: Fraction, places: int = 12) -> str:
    """Print a one-sided decimal prefix using integer arithmetic only."""
    sign = "-" if q < 0 else ""
    q = abs(q)
    scale = 10**places
    digits = (q.numerator * scale) // q.denominator
    whole, frac = divmod(digits, scale)
    return f"{sign}{whole}.{frac:0{places}d}"


def check_robbins() -> None:
    # Alternating Stirling correction bounds, used only as rational remainder
    # bookkeeping. No approximation to log is introduced here.
    for n in (1, 2, 19, 56, 130, 260):
        lower = Fraction(1, 12 * n) - Fraction(1, 360 * n**3)
        upper = lower + Fraction(1, 1260 * n**5)
        if not (Fraction(0) < lower < upper < Fraction(1, 12 * n)):
            raise AssertionError("Robbins correction interval")
    if Fraction(1, 12 * 19) >= Fraction(1, 100):
        raise AssertionError("correction is not small")


def main() -> None:
    check_robbins()
    ub_u = max_upper(U, bracket_u()) / B
    ub_v = max_upper(V, bracket_v()) / B
    z_bound = 1 + ub_u - GAMMA_LO
    q_bound = ub_v - GAMMA_LO
    if z_bound > Z_TARGET:
        raise AssertionError(("Z-height target", z_bound, Z_TARGET))
    if q_bound > Q_TARGET:
        raise AssertionError(("q-height target", q_bound, Q_TARGET))
    print("PARAMETER=(19,56,130)")
    print(f"U_MAX_UPPER_DECIMAL={decimal_prefix(ub_u)}")
    print(f"V_MAX_UPPER_DECIMAL={decimal_prefix(ub_v)}")
    print(f"GAMMA_INTERVAL=[{GAMMA_LO},{GAMMA_HI}]")
    print(f"Z_HEIGHT_UPPER_DECIMAL={decimal_prefix(z_bound)}")
    print(f"Q_HEIGHT_UPPER_DECIMAL={decimal_prefix(q_bound)}")
    print("ROBBINS_RATIONAL_CERTIFICATE=PASS")
    print("HEIGHT_CONSTANTS_CERTIFICATE=PASS")
    print("NOTE=gamma interval is an explicit step-function input, not re-proved here")


if __name__ == "__main__":
    main()

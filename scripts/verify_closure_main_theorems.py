from __future__ import annotations
import sys
from fractions import Fraction
from math import isqrt
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_R_mh_kernel import lcm_upto, local_coefficients, harmonic

def vp(x:int,p:int)->int:
    x=abs(x)
    if x==0:return 10**9
    e=0
    while x%p==0:e+=1;x//=p
    return e

def primes(n:int):
    s=bytearray(b'\x01')*(n+1)
    if n>=0:s[0]=0
    if n>=1:s[1]=0
    for p in range(2,isqrt(n)+1):
        if s[p]:s[p*p:n+1:p]=b'\x00'*(((n-p*p)//p)+1)
    return [p for p in range(2,n+1) if s[p]]

def main():
    cases=checks=0
    for n in range(6,61):
        L=lcm_upto(n)
        for m in range(n//2):
            for h in range(2*m+1):
                cases+=1
                rows=[local_coefficients(n,m,h,a) for a in range(m+1)]
                Q=sum(A for A,_ in rows)
                P=Fraction(0)
                for a,(A,B) in enumerate(rows):
                    tail2=sum((Fraction(1,j*j) for j in range(n-a+1,n+1)),Fraction(0))
                    tail1=sum((Fraction(1,j) for j in range(n-a+1,n+1)),Fraction(0))
                    P += A*(harmonic(a,2)+tail2)+B*(harmonic(a)-tail1)
                L2P=L*L*P
                assert L2P.denominator==1
                for p in primes(n):
                    if 2*p>n:
                        checks+=1
                        assert vp(L2P.numerator,p)>=1
    print(f"CASES={cases}")
    print(f"TOP_VALUATION_CHECKS={checks}")
    print("FINITE_CLOSURE_AUDIT=PASS")
    print("ASYMPTOTIC_HEIGHT_CLOSURE=OPEN_INPUT")
if __name__=='__main__': main()

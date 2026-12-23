"""Exact finite audit. Requires Python >=3.10 and SymPy. Run without -O."""
from math import lcm, prod, isqrt
from fractions import Fraction
from random import Random
from bisect import bisect_right
from sympy import primerange, isprime, jacobi_symbol, Rational
from pathlib import Path
from hashlib import sha256
from time import perf_counter
if not __debug__:
    raise RuntimeError("Assertions must be enabled")
start = perf_counter()

def hit(ds):
    return bool(ds) and all(d in (-1,0,1) for d in ds) and abs(sum(
        Fraction(d,k) for k,d in enumerate(ds,1))) == Fraction(1,lcm(*range(1,len(ds)+1)))

def excludes(n,L,p):
    return isprime(p) and p<=n<2*p and L%p==0 and pow(L//p,2,p)!=1

cases=[(1,),(0,1),(0,1,-1),(0,0,1,-1)]
for ds in cases:
    assert hit(ds) and hit([-i for i in ds])
    assert sum(Rational(d,k) for k,d in enumerate(ds,1))==Rational(1,lcm(*range(1,len(ds)+1)))
assert not hit((0,0)) and not hit((1,1)) and not hit((2,-3))
assert excludes(5,60,5) and excludes(6,60,5)
assert not excludes(4,12,3) and not excludes(10,2520,5) and not excludes(6,60,6)
rng=Random(317)
for _ in range(100):
    n=rng.randint(1,10)
    ds=[rng.randint(-1,1) for _ in range(n)]
    L=lcm(*range(1,n+1))
    assert hit(ds)==(abs(sum(d*(L//k) for k,d in enumerate(ds,1)))==1)
print('Small witnesses, boundary and random tests OK')

def audit_qr():
    ps=list(primerange(2,2001))
    L=1
    empty,neg,surv,tests,kills=[],0,[],0,0
    for n in range(1,2001):
        L=lcm(L,n)
        if n<10: continue
        top=[p for p in ps if p<=n<2*p and p%4==1]
        if not top: empty.append(n)
        S=prod(top)
        vals=[pow(L//p,(p-1)//2,p) for p in top]
        assert all(v in (1,p-1) for p,v in zip(top,vals))
        sign=(-1)**sum(v!=1 for v in vals)
        assert sign==jacobi_symbol(L//S,S)
        neg+=sign<0
        if all(v==1 for v in vals): surv.append(n)
        for p in ps:
            if 2*p<=n<3*p and p%24==1:
                tests+=1
                kills+=pow(L//p,(p-1)//2,p)!=1
    assert (len(empty),neg,max(surv))==(3,966,88)
    print('QR empty, global -1, pointwise survivors incl. empty:',empty,neg,surv)
    print('Layer two (n,p) tests, negative symbols:',tests,kills)

def cover(limit):
    # L changes only at a prime power. Certify one prime for a whole plateau.
    ps=list(primerange(2,limit+1))
    jumps=[]
    for p in ps:
        q=p
        while q<=limit:
            jumps.append((q,p))
            q*=p
    jumps.sort()
    jumps.append((limit+1,1))
    L=1
    count=0
    rows=[]
    for (a,f),(b,_) in zip(jumps,jumps[1:]):
        L*=f
        if a<5: continue
        j=bisect_right(ps,a)
        while j:
            j-=1
            p=ps[j]
            assert b-1<2*p, ('no witness',a,b-1)
            if excludes(b-1,L,p): break
        assert p<=a and isprime(p) and b-1<2*p
        r=L%(p*p)
        assert r%p==0 and r//p not in (0,1,p-1)
        rows.append(f'{a},{b-1},{p},{r//p}\n')
        count+=b-a
    assert count==limit-4
    data=('first,last,p,L_over_p_mod_p\n'+''.join(rows)).encode()
    path=Path(__file__).with_name('cover.csv')
    if path.exists(): assert data==path.read_bytes()
    else: path.write_bytes(data)
    print('Range, covered, plateau count, SHA256:',(5,limit),count,len(rows),sha256(data).hexdigest())
audit_qr()
cover(200000)
print('Success in',round(perf_counter()-start,2),'seconds')

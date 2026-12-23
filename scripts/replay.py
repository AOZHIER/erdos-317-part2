"""Verify the supplied intervals independently with trial division and the LCM jump rule."""
from pathlib import Path
from csv import reader
from math import isqrt
if not __debug__:
    raise RuntimeError('Assertions must be enabled')

def prime(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))

def verify(rows, end):
    factors={}
    for p in range(2,end+1):
        if prime(p):
            t=p
            while t<=end:
                factors[t]=p
                t*=p
    current=12
    first=5
    count=0
    for a,b,p,r in rows:
        assert first==a<=b<=end
        assert prime(p) and p<=a and b<2*p
        assert a in factors and (b==end or b+1 in factors)
        assert all(k not in factors for k in range(a+1,b+1))
        current*=factors[a]
        assert current%(p*p)==p*r and 0<r<p
        assert (r*r-1)%p
        first=b+1
        count+=1
    assert first==end+1
    return count

assert verify([(5,6,5,2),(7,7,7,4)],7)==2
for bad in [[(5,6,5,1)],[(5,6,3,2)],[(5,7,5,2)],[(6,6,5,2)],[]]:
    try:
        verify(bad,7 if bad and bad[0][1]==7 else 6)
    except AssertionError:
        continue
    raise ValueError('malformed certificate accepted')
with Path(__file__).with_name('cover.csv').open(encoding='ascii') as f:
    data=reader(f)
    assert next(data)==['first','last','p','L_over_p_mod_p']
    total=verify((tuple(map(int,row)) for row in data),200000)
print('Independent replay OK for [5,200000], intervals:',total)

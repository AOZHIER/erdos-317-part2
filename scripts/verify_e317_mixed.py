"""Independent exact certificates for the E317 mixed-sign note. Run with -B.
Only Python integers, rational intervals and SymPy identities. No imported P1 code.
The prime number theorem and the asymptotic implications remain on paper.
"""
from fractions import Fraction as F
from math import comb, gcd, isqrt, lcm, prod
import sympy as sp

if not __debug__:
    raise ValueError("use assertions")


def log_bounds(x):
    """Positive atanh expansion after rescaling by powers of two."""
    x = F(x)
    assert x > 0
    b = 0
    while x > 2:
        x /= 2
        b += 1
    while x < 1:
        x *= 2
        b -= 1
    def at(y):
        w = (y-1)/(y+1)
        lo = 2*sum(w**j/j for j in range(1,51,2))
        return lo, lo+2*w**51/(51*(1-w*w))
    l,h = at(x)
    a,c = at(F(2))
    return l+min(b*a,b*c), h+max(b*a,b*c)


def entropy(terms):
    lo = hi = F(0)
    for sign,x in terms:
        if x:
            a,b = log_bounds(x)
            lo += x*min(sign*a,sign*b)
            hi += x*max(sign*a,sign*b)
    return lo,hi


def peak(A,M,B):
    # h=A*k, m=M*k, n=B*k+r. The critical points are bracketed separately.
    g = B-2*M
    def I(t):
        return t*t*(t+B-M)-(t-A)*(t+M)*(t+B)
    def Q(t):
        return (A-t)*(B-t)*(M-t)-t*t*(2*M-t)
    def locate(f,l,h):
        l,h = F(l),F(h)
        assert f(l)>0 and f(h)<0
        for _ in range(70):
            c = (l+h)/2
            if f(c)>0:
                l = c
            else:
                h = c
        return l,h
    l,h = locate(I,A,100*B)
    u,v = locate(Q,0,A)
    # Entropy derivative is log of the indicated ratio. Each factor at a root
    # and between its endpoints is in [1/100, 1000]. Crude Lipschitz bound 100.
    assert l-A>F(1,100) and h+B<1000 and u>F(1,100) and A-v>F(1,100)
    assert log_bounds(1000)[1]<7
    a,b = entropy([(1,B),(-1,A),(-1,g),(2,l),(1,l+B-M),
                   (-1,l-A),(-1,l+M),(-1,l+B)])
    c,d = entropy([(1,A),(1,B),(-2,u),(-1,A-u),(-1,B-u),
                   (1,2*M-u),(-1,M),(-1,M-u)])
    return (a-100*(h-l))/B,(b+100*(h-l))/B,(c-100*(v-u))/B,(d+100*(v-u))/B


def weight(A,M,B,t):
    u,e,z,v = ((c*t)%1 for c in (A,B-2*M,B-M,B))
    N = 1-u
    once = v>u+e and (z<e or z>min(v,N))
    base = z<e and z>min(v,N)
    extra = base and z>max(v,N) and e-v<N
    assert not (once and base)
    return int(once)+int(base)+int(extra)


def mass(A,M,B,J=100):
    # Values are constant between successive breakpoints. For j >= J bound
    # the sum of the integrals of (j+t)^-2 by the integral test.
    breaks = {F(1,B), F(2,B)}
    for d in [A,B-2*M,B-M,B,M,B-M+A,2*M-A]:
        breaks.update(F(i,d) for i in range(d+1))
    xs = sorted(breaks)
    unit = 10**15
    floored = count = 0
    width = F(0)
    for l,h in zip(xs,xs[1:]):
        t = (l+h)/2
        e = weight(A,M,B,t)
        if B == 7:
            assert e == int(F(1,5)<t<F(1,3) or F(2,5)<t<F(3,7)
                            or F(4,7)<t<F(2,3) or F(4,5)<t) + int(F(3,5)<t<F(2,3))
        if not e:
            continue
        width += e*(h-l)
        for j in range(int(t < F(1,B)),J):
            # Use integer arithmetic to avoid adding large unrelated denominators.
            num = e*(h.numerator*l.denominator-l.numerator*h.denominator)
            den = (j*l.denominator+l.numerator)*(j*h.denominator+h.numerator)
            floored += unit*num//den
            count += 1
    return ((F(floored,unit)+width/(J+1))/B,
            (F(floored+count,unit)+width*(F(1,J)+F(1,J*J)))/B)


def enclose(l,h):
    D = 10**8
    return (int(l*D//1),-int(-h*D//1))


def constants():
    for A,M,B in [(1,3,7),(19,56,130)]:
        a,b,c,d = peak(A,M,B)
        l,h = mass(A,M,B,400 if B==7 else 100)
        print((A,M,B), "1e-8 units: I Q G normalized_Z normalized_q",
              enclose(a,b),enclose(c,d),enclose(l,h),enclose(1+a-h,1+b-l),enclose(c-h,d-l))
        if B == 7:
            assert F("-.3264") < 7*a and 7*b < F("-.3263") and 7*d<F("6.5333")
            assert F(".48290") < 1+a-h and 1+b-l < F(".48292")
            assert F(".46284") < c-h and d-l < F(".46286")
        else:
            assert l>F(".46464") and b<F("-.05838") and d<F(".94129")
            assert 1+b-l<F(".477") and d-l<F(".477")


def raw(m,n,h):
    # Independent residue computation from a product of consecutive factors.
    # Exact factorial formula after cancelling the middle poles.
    f = [1]
    H = [0]
    L = lcm(*range(1,n+1))
    for i in range(1,n+1):
        H.append(H[-1]+L//i)
        f.append(f[-1]*i)
    for i in range(n+1,n+h+1):
        f.append(f[-1]*i)
    g = n-2*m-1
    C = [0]*(n+1)
    for i in range(m+1):
        c1 = (-1)**(i+h)*f[n]*f[i+h]*f[n-m-i-1]
        c2 = f[h]*f[g]*f[i]**2*f[m-i]*f[n-i]
        C[i],r = divmod(c1,c2)
        assert not r
        c3 = (-1)**(i+h+1)*f[n]*f[n-i+h]*f[n-m-i-1]
        c4 = f[h]*f[g]*f[i]*f[m-i]*f[n-i]**2
        C[n-i],r = divmod(c3,c4)
        assert not r
    assert sum(C)==sum(i*c for i,c in enumerate(C))==0
    q = sum(C[:m+1])
    y = -sum(i*C[i] for i in range(m+1))
    z = -sum(x*t for x,t in zip(C,H))
    w = sum(i*x*t for i,(x,t) in enumerate(zip(C,H)))
    assert z>0 and w>0 and (-1)**(h+m)*q>0 and 0 < -y*q <= n*q*q
    assert (q*w-y*z)*f[m]**3*f[g] == (-1)**(h+m)*L*f[2*m-h-1]*f[n-m+h]
    return L, H[-1], (q,z,y,w)


def multiplicity(n,m,h,p):
    u,v,w,e,z = (a%p for a in [h,n,m,n-2*m-1,n-m-1])
    N = p-1-u
    if v>u+e+1 and (z<e or z>=min(v,N)):
        if p>n//2 and (p>=2*m-h or p>n-m+h):
            return 0
        return 1
    if z<e and z>=min(v,N):
        assert 2*p <= n
        return 1+int(z>=max(v,N) and e-v<N)
    return 0


def test_raw():
    # General h, including the boundary h=2m-1. Two direct determinant fixtures.
    assert raw(1,3,0)[2][0] == -2
    assert raw(1,4,0)[2][0] == -2
    for m in range(1,8):
        for n in range(2*m+1,2*m+8):
            for h in range(2*m):
                raw(m,n,h)
    checks = [0]*6
    powers = [0]*3
    inner = forms = 0
    for B,M,A,ks,rs in [(7,3,1,range(5,53),range(7)),
                         (130,56,19,range(1,4),range(130))]:
        for k in ks:
            for r in rs:
                n,m,h = B*k+r,M*k,A*k
                if n>=4*m or n-m+h>=2*(m+1) or n-2*m-1>=m:
                    continue
                L,X,data = raw(m,n,h)
                forms += 1
                q,z,y,w = data
                for p in sp.primerange(5,n+1):
                    if p*p<=n:
                        continue
                    ex = multiplicity(n,m,h,p)
                    assert gcd(*data)%p**ex == 0, (n,m,h,p,ex)
                    powers[ex]+=1
                    if 2*p>n:
                        assert (X*q-z)%p**(1+ex)==(X*y-w)%p**(1+ex)==0
                        checks[1]+=1
                    if m<p and 2*p<=n and 2*m-h>p and 2*m<2*p and n-m+h<2*p:
                        assert (2*z-(L//p)*q)%(p*p)==(2*w-(L//p)*y)%(p*p)==0
                        checks[2]+=1
                    if 3*p<=n<4*p and m<2*p and h<p and n-2*m-1<p and n-m+h>=2*p:
                        assert (6*z+(L//p)*q)%p==(6*w+(L//p)*y)%p==0, (n,p)
                        checks[3]+=1
                    if 4*p<=n<5*p and 2*p<=m<3*p and h<p and n-2*m-1<p and n-m+h>=3*p:
                        assert (12*z-(L//p)*q)%p==(12*w-(L//p)*y)%p==0
                        checks[4]+=1
                    if (5*p<=n<6*p and 2*p<=m<3*p and h<p and n-2*m-1<p
                            and 3*p<=n-m+h<4*p):
                        assert (30*z-(L//p)*q)%p==(30*w-(L//p)*y)%p==0
                        checks[5]+=1
                    if B==130 and r==0:
                        # Check the actual normalized bands including their cutoffs.
                        if m<p<=n//2:
                            assert ex==1
                        if (3*p<=n<4*p or (4*p<=n<5*p and 2*p<=m)
                                or (n-m+h<4*p and 5*p<=n)):
                            assert ex==0
                    if B == 7:
                        j,u = divmod(k,p)
                        if (7*u>3*p and 7*u+r<4*p and abs(2*u-p)>r+2):
                            high = sum((-1)**i*comb(7*j+3,i)*comb(j+i,j)*comb(4*j+1-i,j)
                                       for i in range(3*j+2))
                            if high%p:
                                assert q%p or y%p
                            inner+=1
    assert all(checks[1:]) and all(powers) and inner
    print("forms",forms,"plus 392 determinant fixtures, powers/bands",powers,checks[1:],"central",inner)


def symbols():
    m,n,h,x = sp.symbols("m n h x")
    d = 2*m-h-1
    e = (h+1)*(m+n)-m*n
    f = m*n*(h+1)
    assert sp.expand(x**2*(x+n-m)-(x-h-1)*(x+m)*(x+n)
                     -(-d*x*x+e*x+f)) == 0
    left = sp.Matrix([[-h-1,1],[f/d,e/d-h-1]])/(h+1)
    assert sp.cancel(left.det()+(n-m+h+1)/d)==0
    u,v,w,b = sp.symbols("u v w b")
    for k in range(10):
        poly = sp.Poly(x*x*(w+b+1-x)*(x-1)**k+(v-x)*(u+1+x)*(w-x)*x**k,x)
        assert poly.degree()==k+2 and poly.LC()==b+u+2+k-v
    for d0 in range(9):
        for v0 in range(12):
            assert sum(comb(v0+d0-y,d0)*comb(d0+y,d0) for y in range(v0+1)) == comb(
                v0+2*d0+1,2*d0+1)
    # Two known top obstructions, two small cutoffs satisfying all top digits.
    def passes(N):
        l = lcm(*range(1,N+1))
        return all((l//p)**2%p==1 for p in sp.primerange(N//2+1,N+1))
    assert passes(3) and passes(4) and not passes(5) and not passes(7)
    print("symbolic checks and fixtures OK, SymPy",sp.__version__)


def finite_lattices():
    # Exhaust only the pigeonhole box in two dimensions, without reducing signs.
    rows = []
    for n in range(3,47):
        L = lcm(*range(1,n+1))
        X = sum(L//i for i in range(1,n+1))
        P = prod(sp.primerange(n//2+1,n+1))
        assert gcd(P,X)==1
        def vector(u):
            v = (u*X+P//2)%P-P//2
            return max(u,abs(v)),u,v
        mu,u,v = min(vector(j) for j in range(1,isqrt(P)+1))
        assert mu**2<=P and v and (u*X-v)%P==0
        if (X*X-1)%P==0:
            assert mu == min(P//gcd(P,X-1),P//gcd(P,X+1))
        for K,Q,x,y in rows:
            assert (v*x-(L//K)*y*u)%gcd(P,Q)==0
        if rows:
            K,Q,_,_ = rows[-1]
            assert P*Q//gcd(P,Q)**2<=n and L//K<=n
        rows.append((L,P,u,v))
    # The large regime has 130 possible integer endpoint offsets.
    count = [0]*6
    # For k >= 19 even r=129 has g < (n-m+h)/4. k=14 does not.
    k = 19
    h,m = 19*k,56*k
    for r in range(130):
        n = 130*k+r
        for p in sp.primerange((n-m+h)//4+1,n+1):
            j = n//p
            if (j==2 and p<=m) or (j==4 and 2*p>m):
                continue
            assert 1<=j<=5
            ex = multiplicity(n,m,h,p)
            if j==1:
                assert ex<=1
            elif j==2:
                assert ex==1 and 2*m-h>p and n-m+h<2*p
            else:
                b=m//p
                assert b==(1 if j==3 else 2) and ex==0
                assert (b+1)*p<=n-m+h<(b+2)*p and max(h,n-2*m-1)<p
            count[j]+=1
    print("shortest lattice points n=3..46 and all 130 offsets OK",count[1:])


if __name__ == "__main__":
    symbols()
    constants()
    test_raw()
    finite_lattices()
    print("PASS_TIER_3: finite arithmetic and identities only")

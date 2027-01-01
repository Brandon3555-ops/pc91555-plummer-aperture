"""Exact checks for PC-91555 with one final floating-point illustration."""
from math import isqrt, gamma, pi, sqrt
from fractions import Fraction as F

# (100a, 100u, 10^6 b) in the step construction.
table = [
    (72, 6, 26150), (71, 10, 5528), (69, 14, 19603), (70, 14, 208),
    (68, 18, 18582), (66, 22, 19029), (64, 26, 18890), (61, 30, 18057),
    (55, 34, 16296)
]
layers = [(F(a, 100), F(u, 100), F(b, 1000000)) for a, u, b in table]
Q = 10**18


def lower_root(x):
    assert x >= 0
    return F(isqrt(x.numerator*Q*Q//x.denominator), Q)


def upper_root(x):
    return lower_root(x) + F(1, Q)


def upper_T(x, a, u):
    def term(y):
        return upper_root((1-y*u)**3/(1-y*x)**5)
    return (1-a*a)/(a*a)*((term(a)+term(-a))/2-1)


def check_diffusion():
    # Sample the exact edge identities on all pairs from a rational grid.
    def sigma(x):
        return x*(1-x*x)
    count = 0
    for i in range(1, 31):
        for j in range(i+1, 32):
            l, r = F(i, 32), F(j, 32)
            E = l*r*(1+l*r)/(l+r)
            w = (1-l*l)*(1-r*r)/(l+r)
            el = r*r*(1+l*l+2*l*r)/(l+r)**2
            er = l*l*(1+r*r+2*l*r)/(l+r)**2
            A = el*sigma(l)/sigma(E)
            B = er*sigma(r)/sigma(E)
            corr = (1-A*A-B*B)/(2*A*B)
            assert abs(A-B) < 1 < A+B and -1 < corr < 1
            ey, ez = A*sigma(E), B*sigma(E)
            cy = -2*l*l-sigma(l)/(l+r)
            cz = -2*r*r-sigma(r)/(l+r)
            def cov(a, b, c, d):
                return a*c+b*d+corr*(a*d+b*c)
            assert cov(ey, ez, ey, ez) == sigma(E)**2
            alpha = cov(ey, ez, cy, cz)
            beta = cov(cy, cz, cy, cz)
            g = cov(cy, cz, 1, 0)
            for x in (l,r):
                v = w*x*x/(1-x*x)
                assert x-E-v == 0
                slope = sigma(x)-2*v
                assert sigma(E)**2+2*alpha*v+beta*v*v == slope**2
                if x == l:
                    assert alpha+beta*v == slope*g
            count += 1
    print("Verified moving-edge identities on", count, "rational pairs.")


def check_step():
    # For an interval [x,y), active steps are decided at x.
    # All step thresholds lie on the initial grid. T is increasing in energy.
    cells = 0
    def check(x, y, depth):
        nonlocal cells
        cells += 1
        left = sum(b*upper_T(y, a, u) for a, u, b in layers if u <= x)
        if left < F(9999, 10000)*lower_root(x**7):
            return
        assert depth < 23, (x, y, float(left/x**3.5))
        mid = (x+y)/2
        check(x, mid, depth+1)
        check(mid, y, depth+1)
    for j in range(6, 100):
        check(F(j, 100), F(j+1, 100), 0)
    # B(9/2,3/2) = 7*pi/256, with pi < 355/113.
    budget = sum(2*b*lower_root((1-u)**3)/(1-a*a) for a,u,b in layers)
    budget /= 7*F(355,113)/256
    assert budget > F(437,100)
    print("Certified strict step inequalities on", cells, "intervals including splits.")
    print("Certified limiting central budget above 4.37.")


if __name__ == "__main__":
    check_step()
    check_diffusion()
    def B(x, y):
        return gamma(x)*gamma(y)/gamma(x+y)
    a = 48*sqrt(2)/(5*pi)
    D0 = 8*sqrt(2)*a/(3*1.75)
    L = a*B(21/4, 1/2)*B(31/8, 1/2)/(54*sqrt(2))
    print("Illustrative coefficient at budget 4.37: %.9f" % (L*sqrt(D0/4.37)))
    print("Finite checks only. Convergence is proved in the written argument.")

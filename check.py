"""Exact trace test for real integer matrices divided by a common norm."""
from fractions import Fraction as F
from itertools import permutations, product
from math import factorial, prod
from functools import lru_cache
from json import load
from sys import argv


def require(ok):
    if not ok:
        raise ValueError("invalid matrix or certificate")


def parts(n):
    return [(a,b,n-a-b) for a in range(n+1) for b in range(a+1)
            if 0 <= n-a-b <= b]


def extract(lam, trace):
    value = 0
    for p in permutations(range(3)):
        h = tuple(lam[i]-i+p[i] for i in range(3))
        if min(h) < 0:
            continue
        sign = (-1)**sum(p[i] > p[j] for j in range(3) for i in range(j))
        value += sign * trace(tuple(sorted(h, reverse=True)))
    return value


def dimension(lam):
    return extract(lam, lambda h: factorial(sum(h))//prod(map(factorial,h)))


def cycle(n):
    require(type(n) is int and n >= 3 and n%2 == 1 and
            all(n%k for k in range(2,n)))
    # For a prime cycle, the only fixed words of nonidentity powers are constant.
    def trace(h):
        size = factorial(n)//prod(map(factorial,h))
        return (size+n-1)//n if h[0] == n else size//n
    return {l:F(extract(l,trace),dimension(l)) for l in parts(n)}


def evaluate(M):
    require(type(M) is list and len(M) >= 3)
    n = len(M)
    require(all(type(row) is list and len(row) == n and
                all(type(x) is int for x in row) for row in M))
    D = sum(x*x for x in M[0])
    require(D > 0 and all(sum(a*b for a,b in zip(row,col)) == (i == j)*D
                         for i,row in enumerate(M) for j,col in enumerate(M)))

    @lru_cache(None)
    def weights(I):
        poly = {(0,)*n:1}
        for i in I:
            new = {}
            for s,v in poly.items():
                for j,row in enumerate(M):
                    if row[i]:
                        t = s[:j]+(s[j]+1,)+s[j+1:]
                        new[t] = new.get(t,0) + v*row[i]
            poly = {s:v for s,v in new.items() if v}
        out = {s:v*v*prod(map(factorial,s)) for s,v in poly.items()}
        require(sum(out.values()) == D**len(I))
        return out

    accepted = weights(tuple(range(n)))
    traces = {lam:0 for lam in parts(n)}
    for word in product(range(3), repeat=n):
        groups = [tuple(i for i,x in enumerate(word) if x == a) for a in range(3)]
        lam = tuple(map(len,groups))
        if lam not in traces:
            continue
        for triple in product(*(weights(group).items() for group in groups)):
            s = tuple(map(sum,zip(*(x for x,w in triple))))
            if s in accepted:
                traces[lam] += prod(w for x,w in triple)
    values = {l:F(extract(l,traces.get),D**n * dimension(l)) for l in parts(n)}
    require(values[n,0,0] == 1 and all(0 <= x <= 1 for x in values.values()))
    return values


def error(values):
    return max(x for l,x in values.items() if l[1])


def tests():
    M = [[1,1,1,1,0],[1,-1,1,-1,0],[1,1,-1,-1,0],[1,-1,-1,1,0],[0,0,0,0,2]]
    H, A = evaluate(M), cycle(5)
    B = {l:(3*A[l]+H[l])/4 for l in A}
    for l in sorted(B,reverse=True):
        print(l, dimension(l), A[l], H[l], B[l])
    print("errors",error(A),error(H),error(B))
    require((error(A),error(H),error(B)) == (F(1,3),F(2,5),F(1,4)))
    require(error(cycle(3)) == 1 and error(cycle(11)) == F(1,9))
    for bad in [[], M[:-1], M[:4]+[M[0]], M[:4]+[[0,0,0,0,1]],
                M[:4]+[[0,0,0,0,2.0]]]:
        try:
            evaluate(bad)
        except ValueError:
            continue
        raise ValueError("accepted invalid input")
    print("five invalid matrices rejected")


if __name__ == "__main__":
    if len(argv) == 1:
        tests()
    elif len(argv) == 2:
        with open(argv[1],encoding="utf-8") as src:
            data = evaluate(load(src))
        for key in sorted(data,reverse=True):
            print(key,data[key])
        print("error",error(data))
    else:
        raise SystemExit("usage: python3 -B check.py [matrix.json]")

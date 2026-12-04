"""Exact finite checks for the biased-cycle proof. Run with Python 3."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import isqrt


def multiply(a, b):
    cols = list(zip(*b))
    return [[sum(x*y for x, y in zip(row, col)) for col in cols] for row in a]


def power(a, t):
    n = len(a)
    result = [[int(i == j) for j in range(n)] for i in range(n)]
    while t:
        if t % 2:
            result = multiply(result, a)
        t //= 2
        if t:
            a = multiply(a, a)
    return result


def routes(n, x, jump, offset, hubs):
    """Convert one forward itinerary into successive forced and ordinary rows."""
    total = 3*n + offset
    legs = [(x, total)]
    if jump:
        start, end = jump
        dist = (start-x) % n
        legs = [(x, dist), (end, total-dist)]
    rows = []
    for j, (start, length) in enumerate(legs):
        if j:
            rows.append("jump")
        for i in range(length):
            if i == 0 or (start+i) % n in hubs:
                rows.append("force")
            elif rows[-1] == "force":
                rows.append("avoid")
            else:
                rows.append("walk")
    return rows


def route_count(rows, t, p, q, a):
    count = [1] + [0]*len(rows)
    for _ in range(t):
        nxt = [0]*len(count)
        for i, kind in enumerate(rows):
            value = count[i]
            if not value:
                continue
            nxt[i+1] += value * (a if kind == "jump" else p)
            if kind in ("walk", "avoid"):
                nxt[i] += value * (8-p-q)
            if kind == "walk":
                nxt[i-1] += value*q
        count = nxt
    return count[-1]


def check_blocks():
    cases = counts = paths = 0
    least = F(1)
    for n in range(5, 10):
        for p, q in [(4, 1), (5, 0)]:
            a = 8-p-q
            m = 24*n // (p-q)
            for tail in permutations(range(1, n), 2):
                ports = (0,) + tail
                arcs = list(zip(ports, ports[1:] + ports[:1]))
                matrix = [[0]*n for _ in range(n)]
                for i in range(n):
                    matrix[i][(i+1) % n] = p
                    matrix[i][(i-1) % n] = q
                    matrix[i][i] = a
                for i, j in arcs:
                    matrix[i][i] -= a
                    matrix[i][j] += a
                assert all(sum(col) == 8 for col in zip(*matrix))
                block = power(matrix, m)
                w = isqrt(n)
                # Whole directed triangle, including its redundant third arc.
                ks = Counter((z+l) % n for l in [0]*3 + [(j-i) % n for i,j in arcs]
                             for z in range(-w,w+1))
                for x in range(n):
                    for disp, multiplicity in ks.items():
                        ratio = F(block[x][(x+disp) % n]*6*(2*w+1),
                                  8**m*multiplicity)
                        assert ratio > 0
                        least = min(least, ratio)
                        counts += 1
                # An independent path automaton exercises start/end at a hub,
                # an adjacent chord, and returning to the starting residue.
                if n <= 7 and tail == (1,n-1):
                    for x, jump, z in product(range(n), [None]+arcs, [-w,0,w]):
                        rows = routes(n, x, jump, z, set(ports))
                        y = (x+z+(jump[1]-jump[0] if jump else 0)) % n
                        assert 0 < route_count(rows,m,p,q,a) <= block[x][y]
                        paths += 1
                cases += 1
    print(f"directed triangle environments {cases}, block entries {counts}, "
          f"independent restricted itinerary counts {paths}")
    print(f"smallest measured block / comparison entry {least} (~{float(least):.6f})")


def drift(b, f):
    return [sum(weight*(f[j]-f[i]) for j,weight in enumerate(row))
            for i,row in enumerate(b)]


def check_current():
    # Directed circulation plus an extra symmetric pair. The two generators differ.
    b = [[0,3,0], [2,0,1], [1,0,0]]
    bt = list(zip(*b))
    n = 5
    checks = 0
    for phi in product(range(-1,2), repeat=3):
        g = drift(b,phi)
        # Gauge u[2]=0. (B+B^T) on the remaining vertices has rows (-6,5),(5,-6).
        u = [F(-6*g[0]-5*g[1],11), F(-5*g[0]-6*g[1],11), F(0)]
        gu = drift(b,u)+[0,0]
        rev = drift(bt,u)+[0,0]
        g.extend([0,0])
        assert all(a+c == d for a,c,d in zip(gu,rev,g))
        def visit(x, depth, f, a, desired, start):
            nonlocal checks
            if depth == 0:
                assert desired == -f-a+rev[start]-rev[x]
                checks += 1
                return
            moves = [((x+1)%n,0), ((x-1)%n,0)]
            if x >= 3 or sum(b[x]) < 3:
                moves.append((x,0))
            if x < 3:
                moves += [(y,u[y]-u[x]) for y,weight in enumerate(b[x]) if weight]
            for y,inc in moves:
                visit(y,depth-1,f+inc-gu[x],a-inc-rev[y],desired+g[x],start)
        for x in range(n):
            visit(x,3,0,0,0,x)
    print(f"asymmetric compensator identities on marked paths {checks}")


def check_arithmetic():
    folds = checks = 0
    for n in range(4,10):
        # A two-edge tree: count distinctness both in labels and in differences.
        by_lengths = Counter(((b-a)%n,(c-b)%n) for a,b,c in permutations(range(n),3))
        for u,v in product(range(n), repeat=2):
            assert by_lengths[u,v] == (n if u and v and (u+v)%n else 0)
            folds += 1
    for r in (1,2,3,4):
        b = 3
        for n in (b**(2*r+2), b**(2*r+2)+113):
            lengths = [n//b**i for i in range(1,r+1)]
            # All larger |h| are controlled by their first coordinate.
            for h in range(1,b**r):
                residues = [min(h*l%n,-h*l%n) for l in lengths]
                assert 2*b*max(residues) >= n
                checks += 1
    print(f"forest injection counts {folds}, mixed-radix frequency checks {checks}")


if __name__ == "__main__":
    check_blocks()
    check_current()
    check_arithmetic()

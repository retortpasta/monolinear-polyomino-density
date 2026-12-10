#!/usr/bin/env python3
"""Independent finite checks. Python >=3.8, no external dependencies."""
from itertools import product

D = ((1, 0), (-1, 0), (0, 1), (0, -1))
SIGNS = tuple(product((-1, 1), repeat=2))
B = {(0,0), (1,0), (0,1), (1,1)}
V = {(-1,0), (0,-1), (2,1), (1,2)}
# An elementary segment in a cell runs between the midpoints of the sides
# incident to a specified corner.  Last two fields specify that corner.
ORBIT = {(1,1,1,1), (1,1,-1,1), (0,1,1,-1), (0,0,-1,1),
         (0,0,-1,-1), (0,0,1,-1), (1,0,-1,1), (1,1,1,-1)}

def step(s, p, side):
    x,y,h,v = s
    if side == 'x':
        return (x+h,y,-h,-v) if (x+h,y) in p else (x,y,h,-v)
    return (x,y+v,-h,-v) if (x,y+v) in p else (x,y,-h,v)

def components(p):
    remaining = {(x,y,h,v) for x,y in p for h,v in SIGNS}
    parts = set()
    while remaining:
        start = next(iter(remaining))
        part, pending = set(), [start]
        while pending:
            s = pending.pop()
            if s in part: continue
            part.add(s)
            for side in ('x','y'):
                t = step(s,p,side)
                assert step(t,p,side) == s
                pending.append(t)
        remaining.difference_update(part)
        parts.add(frozenset(part))
    return parts

def normalize(p):
    a,b = min(x for x,y in p), min(y for x,y in p)
    return tuple(sorted((x-a,y-b) for x,y in p))

def free(p):
    return min(normalize([(h*(y if rev else x), v*(x if rev else y))
                          for x,y in p]) for h,v in SIGNS for rev in (0,1))

def checks(max_n=8):
    expected_fixed = [1,2,6,19,63,216,760,2725]
    expected_free = [1,1,2,5,12,35,108,369]
    expected_mono = [1,1,2,4,11,28,86,273]
    generation = {((0,0),)}
    print("n  fixed  free  monolinear-free  fixed-pattern-occurrences")
    for n in range(1,max_n+1):
        all_free, mono, traps = set(), set(), 0
        next_gen = set()
        for pp in generation:
            p = set(pp)
            pieces = components(p)
            f = free(pp)
            all_free.add(f)
            if len(pieces)==1: mono.add(f)
            for a,b in pp:
                if all((x+a,y+b) in p for x,y in B) and all(
                        (x+a,y+b) not in p for x,y in V):
                    assert frozenset((x+a,y+b,h,v) for x,y,h,v in ORBIT) in pieces
                    assert len(pieces)>=2
                    traps += 1
            if n<max_n:
                for x,y in pp:
                    for dx,dy in D:
                        t = (x+dx,y+dy)
                        if t not in p: next_gen.add(normalize(p|{t}))
        print(n, len(generation), len(all_free), len(mono), traps)
        assert (len(generation),len(all_free),len(mono)) == (
            expected_fixed[n-1],expected_free[n-1],expected_mono[n-1])
        generation = next_gen
    # Validate all 16 fillings of the four optional edge-adjacent cells:
    optional = [(2,0),(-1,1),(1,-1),(0,2)]
    for mask in range(16):
        p = B | {xy for i,xy in enumerate(optional) if mask >> i & 1}
        assert frozenset(ORBIT) in components(p)
    print("All local fillings and enumerations passed.")

if __name__=='__main__': checks()

"""Exact combinatorial checks for the one-dependent process. Python 3."""
from itertools import product
from collections import Counter

def deletion():
    total = 0
    for m in range(1,8):
        for gap in range(m):
            counts=Counter()
            for row in product(range(4),repeat=m):
                color=sum(row)%4
                counts[color,row[:gap]+row[gap+1:]]+=1
                total+=1
            # For each block color and each possible visible word there
            # is exactly one completion of the deleted coordinate.
            assert len(counts)==4**m
            assert min(counts.values())==max(counts.values())==1
    return total

def alignment():
    tests=0
    for m in range(1,50):
        for start in range(-3*m,3*m+1):
            residue=start%m
            j=(start-residue)//m
            for shift in (0,1):
                for h in range(m):
                    position=start+shift*m+h
                    # The value in coordinate (m,h) comes from the block
                    # starting at position-h, in the indicated phase.
                    assert divmod(position-h,m)==(j+shift,residue)
                    tests+=1
    return tests

def partitions():
    # Consider directed transitions between hidden states with allowed
    # colors on transitions. The incoming/outgoing disjointness test
    # is local at a vertex. Enumerate every possible local support pair.
    masks=range(16)
    pairs=[(u,v) for u,v in product(masks,repeat=2) if u&v==0]
    edges=0
    for (u,v),(w,x) in product(pairs,repeat=2):
        if v&w: # some color can occur between these two states
            assert u!=w
            edges+=1
    assert edges>0
    return edges

if __name__=='__main__':
    print(deletion(), "deleted-coordinate tests passed")
    print(alignment(), "phase and block-index tests passed")
    print(partitions(), "local support transitions passed")

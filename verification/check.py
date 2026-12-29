"""An exact low-dimensional support test."""
from itertools import product, combinations
from collections import Counter

points = list(product(range(2), repeat=4))
words = [tuple((x[0]*x[1]+x[2]*x[3]+sum(u*v for u,v in zip(a,x))+b)%2
               for x in points) for a in points for b in (0,1)]
assert min(sum(x!=y for x,y in zip(u,v)) for u,v in combinations(words,2))==8
mags = Counter(16-2*sum(w) for w in words)
assert mags == {4:16,-4:16}
def counts(ix):
    return Counter(tuple(w[i] for i in ix) for w in words)
for ix in combinations(range(16),3):
    assert set(counts(ix).values())=={4}
assert len(counts(range(4)))==8
print("Magnetizations", mags, "three-site marginals uniform, four-site test fails")

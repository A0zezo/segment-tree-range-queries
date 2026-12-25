"""Compare range queries against a plain scan, and show updates staying cheap."""
import random
import time

from segtree import SegmentTree

rng = random.Random(3)
values = [rng.randint(0, 1000) for _ in range(100_000)]
tree = SegmentTree(values)
minimum = SegmentTree(values, combine="min")

def benchmark(span, label):
    ranges = []
    for _ in range(2000):
        start = rng.randrange(0, 100_000 - span)
        ranges.append((start, start + span))
    start = time.perf_counter()
    tree_answers = [tree.query(a, b) for a, b in ranges]
    tree_ms = (time.perf_counter() - start) * 1000
    start = time.perf_counter()
    naive_answers = [sum(values[a:b]) for a, b in ranges]
    naive_ms = (time.perf_counter() - start) * 1000
    print(f"{label}: 2000 queries")
    print(f"  segment tree {tree_ms:8.2f} ms   plain scan {naive_ms:8.2f} ms   "
          f"ratio {naive_ms / tree_ms:5.2f}x")
    print(f"  answers agree: {tree_answers == naive_answers}")


print(f"array of {len(values)} values")
benchmark(50, "short ranges")
benchmark(5_000, "medium ranges")
benchmark(50_000, "long ranges")
print()

print()
index = 5000
values[index] = 0
tree.point_update(index, 0)
minimum.point_update(index, 0)
print(f"after a point update at {index}:")
print(f"  sum of [4990, 5010) = {tree.query(4990, 5010)}")
print(f"  min of the whole array = {minimum.query(0, len(values))}")
print(f"  naive sum of the same range = {sum(values[4990:5010])}")

start = time.perf_counter()
for _ in range(10_000):
    tree.point_update(rng.randrange(100_000), rng.randint(0, 1000))
update_ms = (time.perf_counter() - start) * 1000
print(f"  10,000 point updates: {update_ms:.2f} ms")

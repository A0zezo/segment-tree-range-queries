# segment-tree-range-queries

A segment tree over an array: point updates and range aggregates in O(log n), for sums, minimums or maximums. The demo measures it against plain slicing, and the answer depends on how long the range is.

## Layout

```
segtree/tree.py       SegmentTree
tests/test_tree.py   6 tests
demo.py              the run below
```

## Run it

```
pip install -r requirements.txt
python demo.py
python -m pytest -q
```

## Real output

`python demo.py`:

```
array of 100000 values
short ranges: 2000 queries
  segment tree     2.24 ms   plain scan     0.51 ms   ratio  0.23x
  answers agree: True
medium ranges: 2000 queries
  segment tree     4.10 ms   plain scan    24.15 ms   ratio  5.89x
  answers agree: True
long ranges: 2000 queries
  segment tree     4.94 ms   plain scan   237.06 ms   ratio 48.00x
  answers agree: True


after a point update at 5000:
  sum of [4990, 5010) = 9023
  min of the whole array = 0.0
  naive sum of the same range = 9023
  10,000 point updates: 33.42 ms
```

`python -m pytest -q`:

```
......                                                                   [100%]
6 passed in 0.01s
```

## What the numbers say

- 100,000 values, 2,000 queries per size. Short ranges of 50: tree 2.24 ms, plain scan 0.51 ms, so the tree loses by 4x. Medium ranges of 5,000: tree 4.10 ms against 24.15 ms, 5.9x. Long ranges of 50,000: tree 4.94 ms against 237.06 ms, 48x.
- The tree's cost barely moves with range length, which is the whole point: the scan's cost is linear in the range.
- Answers match a naive scan at every size, and 10,000 point updates take 33.42 ms.
- The test suite compares against naive sums and minimums across 200 random operations with mixed updates and queries.

## Limits

- In pure Python the tree loses on short ranges, because `sum(values[a:b])` runs in C while the query walks Python loops. It wins when the range is long enough, or when the aggregate is expensive, or in a compiled language.
- Point updates only. Range updates (adding a value to every element of a range) need lazy propagation, which is not implemented.
- Sum, min and max only. There is no generic fold and no way to return the index of the minimum.
- Memory is 2x the next power of two, so a 100,001-element array allocates for 262,144.
- Values are converted to float for min and max trees, which loses integer identity.

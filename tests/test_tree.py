import random

import pytest

from segtree import SegmentTree


def test_sum_queries():
    tree = SegmentTree([1, 2, 3, 4, 5])
    assert tree.query(0, 5) == 15
    assert tree.query(1, 3) == 5
    assert tree.query(2, 2) == 0          # empty range


def test_min_and_max():
    values = [5, 3, 8, 1, 9, 2]
    assert SegmentTree(values, combine="min").query(0, 6) == 1
    assert SegmentTree(values, combine="min").query(0, 2) == 3
    assert SegmentTree(values, combine="max").query(1, 4) == 8


def test_point_update():
    tree = SegmentTree([1, 2, 3, 4])
    tree.point_update(2, 10)
    assert tree[2] == 10
    assert tree.query(0, 4) == 17
    assert tree.query(2, 3) == 10


def test_matches_naive_on_random_operations():
    rng = random.Random(4)
    values = [rng.randint(-50, 50) for _ in range(64)]
    tree = SegmentTree(values)
    smallest = SegmentTree(values, combine="min")
    for _ in range(200):
        if rng.random() < 0.3:
            index = rng.randrange(64)
            value = rng.randint(-50, 50)
            values[index] = value
            tree.point_update(index, value)
            smallest.point_update(index, value)
        else:
            start = rng.randrange(64)
            end = rng.randrange(start, 65)
            assert tree.query(start, end) == sum(values[start:end])
            expected = min(values[start:end]) if start < end else float("inf")
            assert smallest.query(start, end) == expected


def test_non_power_of_two_length():
    tree = SegmentTree([7, 1, 9])
    assert tree.query(0, 3) == 17
    assert tree.query(1, 2) == 1


def test_validation():
    with pytest.raises(ValueError):
        SegmentTree([])
    with pytest.raises(ValueError):
        SegmentTree([1], combine="median")
    tree = SegmentTree([1, 2, 3])
    with pytest.raises(IndexError):
        tree.query(0, 4)
    with pytest.raises(IndexError):
        tree.query(2, 1)
    with pytest.raises(IndexError):
        tree.point_update(5, 1)

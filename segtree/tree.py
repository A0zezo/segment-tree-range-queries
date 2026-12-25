"""A segment tree: point updates and range aggregates in O(log n).

The array is stored as a binary tree over index ranges, so a range query visits O(log n) nodes instead
of scanning the range, and an update touches only the path to the leaf. This implementation keeps two
trees, one for sums and one for minimums, because the interesting part is how little changes between
them.
"""
from __future__ import annotations


class SegmentTree:
    def __init__(self, values, combine="sum"):
        data = list(values)
        if not data:
            raise ValueError("need at least one value")
        if combine not in ("sum", "min", "max"):
            raise ValueError("combine must be 'sum', 'min' or 'max'")
        self._combine = combine
        self._size = 1
        while self._size < len(data):
            self._size *= 2
        if combine == "sum":
            identity = 0
            merge = lambda left, right: left + right
        elif combine == "min":
            identity = float("inf")
            merge = min
        else:
            identity = float("-inf")
            merge = max
        self._merge = merge
        self._identity = identity
        self._tree = [identity] * (2 * self._size)
        for index, value in enumerate(data):
            self._tree[self._size + index] = float(value) if combine != "sum" else value
        for node in range(self._size - 1, 0, -1):
            self._tree[node] = merge(self._tree[2 * node], self._tree[2 * node + 1])
        self._length = len(data)

    def __len__(self) -> int:
        return self._length

    def point_update(self, index: int, value) -> None:
        if not 0 <= index < self._length:
            raise IndexError(f"index {index} out of range")
        node = self._size + index
        self._tree[node] = float(value) if self._combine != "sum" else value
        node //= 2
        while node:
            self._tree[node] = self._merge(self._tree[2 * node], self._tree[2 * node + 1])
            node //= 2

    def query(self, start: int, end: int):
        """Aggregate over the half-open range [start, end)."""
        if not 0 <= start <= end <= self._length:
            raise IndexError(f"range [{start}, {end}) is outside 0..{self._length}")
        left = start + self._size
        right = end + self._size
        left_result = self._identity
        right_result = self._identity
        while left < right:
            if left & 1:
                left_result = self._merge(left_result, self._tree[left])
                left += 1
            if right & 1:
                right -= 1
                right_result = self._merge(self._tree[right], right_result)
            left //= 2
            right //= 2
        return self._merge(left_result, right_result)

    def __getitem__(self, index: int):
        if not 0 <= index < self._length:
            raise IndexError(f"index {index} out of range")
        return self._tree[self._size + index]

# SPDX-License-Identifier: Apache-2.0
"""Exact finite diagnostics. No simulation of time constants."""
from fractions import Fraction as Q
from itertools import product

UNIT = ((1, 0), (0, 1), (-1, 0), (0, -1))
STAR = tuple(x for x in product(range(-1, 2), repeat=2) if x != (0, 0))


def neighbours(u, moves):
    a, b = u
    return ((a + x, b + y) for x, y in moves)


def reach(start, domain, moves):
    seen = {start}
    stack = [start]
    while stack:
        for v in neighbours(stack.pop(), moves):
            if v in domain and v not in seen:
                seen.add(v)
                stack.append(v)
    return seen


def check_detours():
    """All nonempty star-connected subsets of a 4 by 4 grid."""
    points = tuple(product(range(4), repeat=2))
    pad = set(product(range(-1, 5), repeat=2))
    count = 0
    holes = 0
    for mask in range(1, 1 << len(points)):
        k = {v for i, v in enumerate(points) if mask & (1 << i)}
        if reach(next(iter(k)), k, STAR) != k:
            continue
        exterior = reach((-1, -1), pad - k, UNIT)
        ring = {v for u in k for v in neighbours(u, STAR)} - k
        ends = {v for u in k for v in neighbours(u, UNIT) if v in exterior}
        assert ends and ends <= reach(next(iter(ends)), ring, UNIT)
        assert len(ring) <= 8 * len(k)
        count += 1
        holes += bool(pad - k - exterior)
    print("Bad components:", count, "including with holes:", holes)


def check_lower():
    """Every boundary point yields one of 8k offsets, including negatives."""
    count = 0
    for k in range(2, 15):
        for size in range(1, 12):
            r = k * size
            offsets = set()
            for a in range(-r, r + 1):
                for b in (-r, r):
                    offsets.update(((a // size, b // size), (b // size, a // size)))
            assert len(offsets) == 8 * k
            assert all(max(abs(u), abs(v)) == k for u, v in offsets)
            count += 1
    print("Lower-test grids:", count)


def check_examples():
    mean = Q(8001, 2000)
    for p in (Q(1, 10), Q(99, 100)):
        assert p + (1 - p) * 1000 > mean and p + (1 - p) * 4 < 4
    q = Q(1, 100)
    actual = 1 - q + q * (3 * (1 - q)**3 + 1000 * (1 - (1 - q)**3))
    assert actual <= 1 - q + q * (3 + 3000 * q) == Q(132, 100) < 4
    p = Q(1, 10)
    assert 6**10 * p**9 < 1
    mixed = 3 * p**3 + (1 - p**3) * mean
    assert mixed == Q(7998999, 2000000) < 4
    print("Replacement cost:", actual, "mixed upper bound:", mixed)


if __name__ == "__main__":
    check_examples()
    check_lower()
    check_detours()

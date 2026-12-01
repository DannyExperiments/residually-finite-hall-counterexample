"""Finite check of the odd-order step in the coset action."""
from itertools import permutations
from math import lcm


def cycle_lengths(permutation):
    unseen = set(range(len(permutation)))
    lengths = []
    while unseen:
        start = next(iter(unseen))
        x = start
        size = 0
        while x in unseen:
            unseen.remove(x)
            size += 1
            x = permutation[x]
        assert x == start
        lengths.append(size)
    return sorted(lengths)


total = 0
conjugate = 0
for size in range(1, 8):
    for permutation in permutations(range(size)):
        total += 1
        square = tuple(permutation[permutation[x]] for x in range(size))
        cycles = cycle_lengths(permutation)
        if cycles == cycle_lengths(square):
            conjugate += 1
            assert lcm(*cycles) % 2 == 1
            assert all(square[x] != x or permutation[x] == x for x in range(size))
assert total == 5913
print(f"{total:,} permutations checked; {conjugate:,} conjugate to their squares.")

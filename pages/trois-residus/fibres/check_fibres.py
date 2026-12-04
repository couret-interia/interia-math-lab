"""Count the fibres of all ordered pair sums of cyclic three-element sets."""

import argparse
import csv
import sys
from collections import Counter
from itertools import combinations
from math import comb


COLUMNS = (
    'modulus', 'supports', 'profiles', 'fibres_of_1', 'fibres_of_2',
    'fibres_of_4', 'equal_pairs', 'half_turn_pairs', 'other_pairs',
)


def row_from_histogram(n, sizes, half_turn_pairs):
    if set(sizes) - {1, 2, 4}:
        raise ValueError(f'Unexpected fibre size at modulus {n}: {sizes}')
    equal_pairs = sum(comb(size, 2) * times for size, times in sizes.items())
    return (n, sum(size * times for size, times in sizes.items()), sum(sizes.values()),
            sizes[1], sizes[2], sizes[4], equal_pairs, half_turn_pairs, equal_pairs - half_turn_pairs)


def enumerate_pairs(n):
    """Use all nine labelled residues. Inspect the supports in every collision."""
    groups = {}
    half_turn_pairs = 0
    for support in combinations(range(n), 3):
        key = tuple(sorted((a + b) % n for a in support for b in support))
        earlier = groups.setdefault(key, [])
        if earlier and n % 2 == 0:
            partner = tuple(sorted((a + n // 2) % n for a in support))
            half_turn_pairs += partner in earlier
        earlier.append(support)
    sizes = Counter(map(len, groups.values()))
    return row_from_histogram(n, sizes, half_turn_pairs)


def polynomial_histogram(n):
    """Independently square the indicator polynomial in base 16, folding at x**n."""
    groups = Counter()
    digits = [1 << (4 * a) for a in range(n)]
    width = 4 * n
    mask = (1 << width) - 1
    for a, b, c in combinations(digits, 3):
        square = (a + b + c) ** 2
        # All coefficients sum to nine, so the fold never carries into the next digit.
        groups[(square & mask) + (square >> width)] += 1
    return Counter(groups.values())


def closed_form(n):
    total = comb(n, 3)
    if n % 2:
        return (n, total, total, total, 0, 0, 0, 0, 0)
    quartets = n // 2 if n % 6 == 0 else 0
    doublets = (total - 4 * quartets) // 2
    return (n, total, doublets + quartets, 0, doublets, quartets,
            total // 2 + 4 * quartets, total // 2, 4 * quartets)


def run(limit, output):
    writer = csv.writer(output, lineterminator='\n')
    writer.writerow(COLUMNS)
    for n in range(3, limit + 1):
        empirical = enumerate_pairs(n)
        histogram = polynomial_histogram(n)
        expected = closed_form(n)
        direct_histogram = {size: count for size, count in zip((1, 2, 4), empirical[3:6]) if count}
        if direct_histogram != histogram or empirical != expected:
            raise RuntimeError(f'Disagreement at n={n}: {empirical}, {histogram}, {expected}')
        writer.writerow(empirical)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--max-n', type=int, default=48, help='last modulus to enumerate (at least 3)')
    args = parser.parse_args()
    if args.max_n < 3:
        parser.error('--max-n must be at least 3')
    run(args.max_n, sys.stdout)

"""Vérification finie des sommes de trois résidus, avec remise et ordre."""

import csv
import sys
from collections import defaultdict
from itertools import combinations
from math import comb


def profil(n, points):
    """Compter les neuf couples ordonnés, diagonale comprise."""
    counts = [0] * n
    for left in points:
        for right in points:
            counts[(left + right) % n] += 1
    return tuple(counts)


def profil_par_parites(n, points):
    """Une contribution par double et deux par paire de points distincts."""
    counts = [0] * n
    for x in points:
        counts[2 * x % n] += 1
    for x, y in combinations(points, 2):
        counts[(x + y) % n] += 2
    return tuple(counts)


def decaler(points, step, n):
    return tuple(sorted((x + step) % n for x in points))


def recenser(n):
    groups = defaultdict(list)
    for points in combinations(range(n), 3):
        signature = profil(n, points)
        if signature != profil_par_parites(n, points) or sum(signature) != 9:
            raise ValueError(f"Décomptes incompatibles pour {points} modulo {n}")
        if n % 2:
            recovered = tuple(x for x in range(n) if signature[2 * x % n] % 2)
            if recovered != points:
                raise ValueError(f"Échec de la reconstruction modulo {n}")
        groups[signature].append(points)

    equal_pairs = 0
    half_turn_pairs = 0
    for group in groups.values():
        for first, second in combinations(group, 2):
            equal_pairs += 1
            if n % 2 == 0 and decaler(first, n // 2, n) == second:
                half_turn_pairs += 1
    return (n, comb(n, 3), len(groups), equal_pairs,
            half_turn_pairs, equal_pairs - half_turn_pairs)


if __name__ == "__main__":
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["n", "ensembles", "profils", "paires_egales", "demi_tours", "autres_paires"])
    writer.writerows(recenser(n) for n in range(3, 25))

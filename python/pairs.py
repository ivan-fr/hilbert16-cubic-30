"""Emit one row per unordered pair of open return brackets."""

from collections import Counter
from itertools import combinations
from .sections import verify_sections


def classify(a, b):
    f, l, r = a
    g, s, t = b
    if not (l < r and s < t):
        raise ValueError("Empty bracket")
    overlap = min(r, t) - max(l, s)
    if overlap < 0:
        return "gap"
    if overlap == 0:
        return "touch"
    if {f, g} == {"Pocket", "Outer"} and max(r, t) < 0:
        return "rectangle"
    raise ValueError(f"Unjustified overlap {a} {b}")


def main():
    bands = verify_sections()
    tally = Counter()
    for (i, a), (j, b) in combinations(enumerate(bands, 1), 2):
        label = classify(a, b)
        tally[label] += 1
        print(i, j, label, sep=",")
    assert tally == {"gap": 381, "touch": 44, "rectangle": 10}


if __name__ == "__main__":
    main()

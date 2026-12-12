"""Check the common constants for the normalized displacement and log multiplier."""

from collections import Counter
from fractions import Fraction as Q
from pathlib import Path

if not __debug__:
    raise RuntimeError("Assertions must be enabled")


def check(e):
    assert 0 < e <= Q("1e-90")
    assert 200 * 101**4 * Q("1e-79") + 1000 * 10**13 * Q("1e-102") < Q("1e-68")
    # Julia truncation and rounding, with max vector error below 1e-64.
    assert 500 * Q("1e-68") + Q("1e-150") < Q("1e-64")
    assert Q(".05") * Q("1e-64") + 2 * Q("1e-90") * 10**19 + Q("1e-150") < Q("1e-64")
    tail = 6 * 10**20 * Q(1, 20) ** 81 * 100
    assert 6 * (1 + sum(range(1, 81))) * Q("1e-64") + tail < Q("1e-59")
    drift = 4 * 10**13 * e
    assert drift < Q("1e-24") and e * 10**13 < Q(1, 2)
    displacement = 10**6 * 2 * 10**11 * drift
    log_error = 10**6 * (2 * 10**29 * drift + 4 * 10**24 * e)
    assert displacement < Q("1e-58")
    assert log_error < Q("1e-41")
    return displacement, log_error


def main():
    eps = Q(Path("data/epsilon.txt").read_text().strip())
    assert eps == Q("1e-90")
    check(eps)
    levels = [s.split() for s in Path("data/levels.tsv").read_text().splitlines()]
    pairs = [(a, b) for a, b in zip(levels, levels[1:]) if a[0] == b[0]]
    report = Path("data/stability.txt").read_text().splitlines()
    tally = Counter()
    for i, ((a, b), line) in enumerate(zip(pairs, report, strict=True), 1):
        assert int(a[2]) * int(b[2]) == -1
        label = "attracting" if int(b[2]) < 0 else "repelling"
        assert line.split() == [str(i), a[0], label]
        tally[label] += 1
    assert tally == {"attracting": 15, "repelling": 15}
    print("### 30 hyperbolic cycles — 15 attracting and 15 repelling")
    print(
        "Both derivative checks match every row. The normalized log-multiplier error is below 10⁻⁴¹ against a margin above 10⁻³⁹. See the paper for the analytic argument."
    )


if __name__ == "__main__":
    main()

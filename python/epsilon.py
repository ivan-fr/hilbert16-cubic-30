"""Finite bounds for transverse barriers on every scaled test oval."""

from fractions import Fraction as Q
from pathlib import Path
from flint import arb as R, ctx
from .sections import verify_sections

if not __debug__:
    raise RuntimeError("Assertions must be enabled")
ctx.prec = 180
p, k, g, d, u, v, b, *_ = map(R, Path("data/params.txt").read_text().split())


def cover(far):
    """Cover the tilted square in x,z=y-px, pruning by gradient or energy."""
    w = R("1e-18") if far else R(1)

    def energy(x, z):
        y = z + p * x
        q = z * z + (p - k) * x * z - d * x * x
        return (
            w * w * (x * x - b * y * y)
            + w * (u * x**3 + v * x * x * y + y**3)
            - q * q
            - (g * x * z) ** 2
        )

    # All selected components are inside: the section is inside and no
    # height of interest can reach any of the four edges.
    for i in range(-1024, 1024):
        t = R(2 * i + 1, 1) / 2
        for edge in (R(-1024), R(1024)):
            assert energy(edge, t) < -11 and energy(t, edge) < -11

    def visit(a, c, r, depth):
        x, z = R(a, r), R(c, r)
        y = z + p * x
        q = z * z + (p - k) * x * z - d * x * x
        gx = (
            2 * w * w * (x - b * p * y)
            + w * ((3 * u + v * p) * x * x + 2 * v * x * y + 3 * p * y * y)
            - 2 * q * ((p - k) * z - 2 * d * x)
            - 2 * g * g * x * z * z
        )
        gz = (
            -2 * b * w * w * y
            + w * (v * x * x + 3 * y * y)
            - 2 * q * (2 * z + (p - k) * x)
            - 2 * g * g * x * x * z
        )
        # Either transformed component is at most twice the gradient norm.
        limit = R("2e-6") if abs(x) < 10 and abs(y) < 10 else R("2e-4")
        if abs(gx) > limit or abs(gz) > limit:
            return 1
        h = energy(x, z)
        if far:
            if h < -11 or h > R("-.09"):
                return 1
        else:
            if (
                h < -2
                or h > 111
                or -R("1e-9") < h < R("1e-9")
                or R(".00011") < h < R("37.59")
            ):
                return 1
            # Inside the rectangle only the Pocket band is needed.
            if h < -R("9e-6") and abs(x) < R(".04") and 0 < y < R(".12"):
                return 1
        if depth >= 100:
            raise ArithmeticError((x, y, h, gx, gz))
        half = r / 2
        return sum(
            visit(a + i, c + j, half, depth + 1)
            for i in (-half, half)
            for j in (-half, half)
        )

    return visit(0, 0, R(1024), 0)


def budgets(eps):
    assert eps > 0
    # Bounds are in Euclidean norm. Use both coordinate components.
    assert 2 * 6 * 2048**3 < 10**12
    assert eps * 10**12 < Q("1e-11")
    assert 2 * 6 * 101**3 < 10**8 and 2 * 18 * 101**2 < 10**8
    assert 6 * 101**2 < 10**6
    assert 2 * (12 * 29 * 101**2 + 6 * 6 * 101 + 4) < 10**10
    assert 500 * 5 * 202 < 10**6
    # N=grad H/|grad H|^2, c=alpha(N), W=N/(1-eps*c).
    assert eps * 10**19 < Q(1, 2)
    assert 10**8 * (10**11 + 10**32) < 10**41
    assert 2 * 10**32 + 4 * 10**11 * eps * 10**41 < 10**33
    time = 2 * 10**14 * eps
    assert 2 * time < Q("1e-10") and 2 * 10**11 * time < Q(1, 2)
    assert 10**33 * time < Q(1, 2)
    # Error after dividing the crossing determinant by eps.
    error = 4 * 10**17 * time
    assert error < Q("1e-51")
    return error


def main():
    eps = Q(Path("data/epsilon.txt").read_text().strip())
    assert eps == Q("1e-90")
    guard = Q("1e-10")
    windows = {
        "Pocket": ("-9e-6", "-1e-9"),
        "Outer": ("-2", "-1e-9"),
        "Merged": ("1e-9", ".00011"),
        "Cap": ("37.59", "111"),
        "Far": ("-11", "-.09"),
    }
    for family, lo, hi in verify_sections():
        scale = Q("1e-72") if family == "Far" else Q(1)
        low, high = map(Q, windows[family])
        assert low < lo * scale - guard and hi * scale + guard < high
        assert (hi - lo) * scale > 2 * guard
    for far in [False, True]:
        print("Far" if far else "Bounded", "gradient cover leaves", cover(far))
    error = budgets(eps)
    print("0 < epsilon <= 1e-90, normalized crossing error <=", error, "< 1e-51")


if __name__ == "__main__":
    main()

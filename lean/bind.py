"""Generate Lean integer input from exact decimal data, or check it for drift."""

from fractions import Fraction
from itertools import groupby
from pathlib import Path
import sys


def scaled(s, digits):
    n = Fraction(s) * 10**digits
    if n.denominator != 1:
        raise ValueError(s)
    return int(n)


data = Path(__file__).resolve().parents[1] / "data"
rows = map(str.split, (data / "levels.tsv").read_text().splitlines())
groups = []
families = ("Pocket", "Outer", "Merged", "Cap", "Far")
for expected, (name, group) in zip(
    families, groupby(rows, lambda row: row[0]), strict=True
):
    if name != expected:
        raise ValueError(name)
    pairs = [(scaled(h, 18), int(sign)) for _, h, sign in group]
    groups.append(f"  -- {name}\n  {pairs}")
source = "def levels : List (List (Int × Int)) := [\n" + ",\n".join(groups) + "\n]\n"
params = (data / "params.txt").read_text().split()
source += f"def params : List Int := {[scaled(s, 90) for s in params]}\n"
epsilon = Fraction((data / "epsilon.txt").read_text().strip())
if epsilon.numerator != 1:
    raise ValueError("Expected a positive reciprocal")
source += f"def epsilonDen : Nat := {epsilon.denominator}\n"
strips = []
for row in (data / "centers.tsv").read_text().splitlines():
    key, name, center, radius = row.split()
    strips.append((families.index(name), scaled(center, 90), scaled(radius, 90)))
source += f"def strips : List (Nat × Int × Int) := {strips}\n"
target = Path(__file__).with_name("Input.lean")
if sys.argv[1:] == ["--write"]:
    target.write_text(source)
elif target.read_text() != source:
    raise SystemExit("Lean input mismatch")

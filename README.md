# Thirty limit cycles in a planar cubic family

[![Verify cubic 30](https://github.com/ivan-fr/hilbert16-cubic-30/actions/workflows/verify.yml/badge.svg)](https://github.com/ivan-fr/hilbert16-cubic-30/actions/workflows/verify.yml)

**Ivan Besevic** · Independent researcher · [ORCID](https://orcid.org/0009-0004-4124-1465)

For every sufficiently small positive $\varepsilon$, the cubic family below has **at least 30 distinct isolated limit cycles**. This gives another witness for $H(3)\ge 30$. The [proof](paper/main.tex) combines an analytic return-map argument with a certificate for 35 oriented integrals. A compiled PDF is available as the `cubic-30-paper` artifact of [successful CI runs](https://github.com/ivan-fr/hilbert16-cubic-30/actions/workflows/verify.yml).

[Alex Gerko's preprint](https://hexagonmath.org/2612.01066v1) already reports exactly 30 hyperbolic limit cycles for a specific field. We adapted that construction by varying the Hamiltonian parameters by continuation and adjusting the perturbation. Here the contribution is a different rational witness with direct graph-based checks. We make no priority claim, give no explicit threshold for $\varepsilon$, and leave hyperbolicity and the exact count open for this family.

## The field

Read [the 13 parameters](data/params.txt) as exact decimals in order $p,k,g,d,u,v,b,L,N,X,Y,T,C$. Define

$$
H=x^2-by^2+ux^3+vx^2y+y^3-((y-px)(y-kx)-dx^2)^2-g^2x^2(y-px)^2,
$$

$$
\Psi=\frac C2+\frac{Lx+Ny}3+\frac{Xx^2+Yxy+Ty^2}4,
\qquad (\dot x,\dot y)=(-H_y,H_x)+\varepsilon\Psi(x,y)(x,y).
$$

On a regular oval the first-order energy displacement is the integral of $\Psi(x\,dy-y\,dx)$ along the Hamiltonian flow. A strict sign change along the same annulus forces an isolated cycle by continuity and analyticity of the return map. The two negative bands that overlap in energy are separated in the plane by a rectangle with nonnegative boundary energy.

| Annulus | Test levels | First sign | Sign changes |
|---|---:|:---:|---:|
| Pocket | 11 | + | 10 |
| Outer | 13 | + | 12 |
| Merged | 6 | + | 5 |
| Cap | 3 | + | 2 |
| Far | 2 | − | 1 |
| **Total** | **35** | | **30** |

## Pairwise disjointness

[Lean](lean/Pairs.lean), [Julia](julia/pairs.jl) and [Python](python/pairs.py) enumerate all **435 unordered pairs** of open return brackets. The [report](data/pairs.csv) lists two one-based bracket indices in table order and the separation reason. Within a family, indices increase with energy.

| Reason | Pairs | Why the two selected cycles are distinct |
|---|---:|---|
| `gap` | 381 | One bracket ends strictly below the other. |
| `touch` | 44 | The shared endpoint has nonzero displacement and belongs to neither open bracket. |
| `rectangle` | 10 | Pocket and Outer overlap in energy on opposite sides of a nonnegative-energy boundary. |

Lean and Julia check the signs of the quartic Bernstein coefficients on the rectangle boundary. Python uses interval subdivision and a bound on the base. CI compares every row and checks that every index pair occurs exactly once. The proof transfers these separations to cycles through one-turn return maps for sufficiently small positive perturbations. No numerical distance between perturbed trajectories is claimed.

## Repository guide

| Directory | Contents |
|---|---|
| [paper/](paper/) | Mathematical argument and error estimates |
| [data/](data/) | Rational parameters, levels, arcs and SHA-256 checksums |
| [python/](python/) | Interval verifiers and Python dependencies |
| [julia/](julia/) | Exact integer verifier |
| [lean/](lean/) | Proofs, input binding and axiom audit |
| [tests/](tests/) | Certificate tampering tests |

## Reproduce the checks

Run from the repository root with Python 3.12, Julia with gzip on PATH, and Lean via elan. Julia uses only its standard library. On macOS replace `sha256sum` with `shasum -a 256`.

```sh
sha256sum -c data/SHA256SUMS
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r python/requirements.txt
python python/sections.py
python python/critical.py
python -m unittest discover -s tests
python python/verify.py
julia --startup-file=no julia/verify.jl
python lean/bind.py
(cd lean && lake build && lake env lean Audit.lean > .lake/actual.txt && diff -u expected.txt .lake/actual.txt)
python -m python.pairs | diff -u data/pairs.csv -
julia --startup-file=no julia/pairs.jl | diff -u data/pairs.csv -
(cd lean && lake env lean --run Report.lean) | diff -u data/pairs.csv -
```

* [mpmath.iv](python/sections.py) checks monotonic sections, energy coverage, rectangle walls and the ordered sign table. [FLINT](python/critical.py) uses rational elimination and certified root isolation to exclude obstructing critical values.
* [Python / Arb](python/verify.py) and [Julia / BigInt](julia/verify.jl) independently check the same 7,818 arcs, vertex brackets, graph residuals, orientation, joins, integral error budgets and final signs. [Mutation tests](tests/test_verify.py) exercise rejection of a wrong vertex, polynomial or sign.
* [Lean 4](lean/Cubic30.lean) checks ordered alternation, counts, parameter bounds, the radial monomial weight and numerical error inequalities. [Input binding](lean/bind.py) compares the Lean integers to the exact data. The analytic return argument and integral evaluation are outside the Lean formalization.
* To build the [note](paper/main.tex), run `cd paper` and `pdflatex main.tex` twice.

## Certificate format

[levels.tsv](data/levels.tsv) lists family, original energy and expected sign. [arcs.txt.gz](data/arcs.txt.gz) contains ASCII rows of integers, grouped cyclically by zero-based level index. Each row is

```text
index  independent_coordinate  x  y  c0  c1  ...  cn
```

The coordinate flag is 0 for x and 1 for y. Divide the vertex coordinates and coefficients by $10^{115}$. Each arc starts at its listed nominal vertex and ends at the next vertex with wraparound. Interpolate the independent coordinate linearly on $[-1,1]$ and approximate the other by the polynomial with ascending coefficients. Far uses both coordinates scaled by $10^{-18}$. The checkers prove that nearby exact arcs exist without assuming the approximations are correct. No search program or external dataset is required.

## Credit and license

Based on Alex Gerko, [*A rational planar cubic vector field with exactly 30 limit cycles*](https://hexagonmath.org/2612.01066v1), Hexagon 2612.01066v1, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The coefficients, verification method and exposition have been changed. ChatGPT (OpenAI) assisted with the computations, verification software and writing. Original software is released under the [MIT license](LICENSE).

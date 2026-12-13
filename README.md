# Thirty hyperbolic limit cycles in a planar cubic family

[![Verify cubic 30](https://github.com/ivan-fr/hilbert16-cubic-30/actions/workflows/verify.yml/badge.svg)](https://github.com/ivan-fr/hilbert16-cubic-30/actions/workflows/verify.yml)

**Ivan Bešević** · Independent researcher · [ORCID](https://orcid.org/0009-0004-4124-1465)

For every $0 < \varepsilon \le 10^{-90}$, the cubic family below has **at least 30 distinct hyperbolic limit cycles, 15 attracting and 15 repelling**. This gives another witness for $H(3)\ge 30$. The [proof](paper/main.tex) combines transverse barriers, local moment derivatives and a bound on the return multiplier.

**[Explore the 30 cycles](https://ivan-fr.github.io/hilbert16-cubic-30/)** · **[Read the paper (PDF)](paper/main.pdf)** · [Download the PDF](https://raw.githubusercontent.com/ivan-fr/hilbert16-cubic-30/main/paper/main.pdf)

[![Phase portrait of the cubic field showing the saddle, cycles 1–29 and the far cycle at a separate scale](docs/cycles-30.png)](https://ivan-fr.github.io/hilbert16-cubic-30/)

*Teal marks attracting cycles and orange marks repelling cycles. The plot uses the certified reference ovals. Select a cycle in the interactive view to see its full contour or zoom in on its section.*

[Alex Gerko's preprint](https://hexagonmath.org/2612.01066v1) already reports exactly 30 hyperbolic limit cycles for a specific field. We adapted that construction by varying the Hamiltonian parameters by continuation and adjusting the perturbation. Here the contribution is a different rational witness with direct graph-based checks. We make no priority claim and leave the exact count open for this family.

## The field

Read [the 13 parameters](data/params.txt) as exact decimals in order $p,k,g,d,u,v,b,L,N,X,Y,T,C$. Define

$$
H=x^2-by^2+ux^3+vx^2y+y^3-((y-px)(y-kx)-dx^2)^2-g^2x^2(y-px)^2,
$$

$$
\Psi=\frac C2+\frac{Lx+Ny}3+\frac{Xx^2+Yxy+Ty^2}4,
\qquad (\dot x,\dot y)=(-H_y,H_x)+\varepsilon\Psi(x,y)(x,y).
$$

On a regular oval the first-order energy displacement is the integral of $\Psi(x\,dy-y\,dx)$ along the Hamiltonian flow. The integral sign determines the crossing direction on a nearby closed curve. Two consecutive curves trap a cycle in forward or reversed time. The two negative bands that overlap in energy are separated in the plane by a rectangle with nonnegative boundary energy.

| Annulus | Test levels | First sign | Sign changes |
|---|---:|:---:|---:|
| Pocket | 11 | + | 10 |
| Outer | 13 | + | 12 |
| Merged | 6 | + | 5 |
| Cap | 3 | + | 2 |
| Far | 2 | − | 1 |
| **Total** | **35** | | **30** |

## Explicit rational field

Take [the certified endpoint](data/epsilon.txt) $\varepsilon=10^{-90}$ together with the 13 rational parameters above. The proof covers the entire positive interval up to this endpoint. The endpoint is a conservative sufficient bound.

* [Python](python/epsilon.py) uses interval subdivision in tilted coordinates. [Julia](julia/epsilon.jl) uses exact tensor Bernstein coefficients in Cartesian coordinates. Both exclude equilibria in the enlarged bands.
* Both arc checks require a signed integral magnitude above $10^{-45}$ on each of the 35 lists. Length below $10^6$ gives a mean magnitude above $10^{-51}$, including for repeated turns.
* The [barrier argument](paper/barriers.tex) bounds the normalized crossing error by $8\times10^{-59}$. Each of the 30 annuli between transverse curves therefore traps an orbit in one time direction. Poincaré–Bendixson and analyticity give isolated cycles.
* The explicit epsilon job runs after the two integral checks, Lean audit and pair comparison. [Lean](lean/Cubic30.lean) checks the endpoint inequalities and energy spacing. The differential-geometric argument is in the paper and remains open to independent review.

## Hyperbolicity

The [stability table](data/stability.txt) identifies a hyperbolic cycle in each of the 30 original brackets. [Thirty smaller intervals](data/centers.tsv) use scaled energy radii of $10^{-19}$, except for the second Outer interval where the radius is $10^{-23}$. The first column is the zero-based lower level index. The [center graphs](data/centers.txt.gz) contain 6,767 arcs in the same format as the original certificate, indexed by center row.

| Family | Attracting | Repelling |
|---|---:|---:|
| Pocket | 5 | 5 |
| Outer | 6 | 6 |
| Merged | 3 | 2 |
| Cap | 1 | 1 |
| Far | 0 | 1 |

[Python / Arb](python/hyperbolic.py) and [Julia](julia/hyperbolic.jl) recompute the center moments and bound their derivatives by two Picard–Fuchs formulations. Julia uses a floating-point inverse as a guess, then checks its residual with integers. The two jobs compare their classifications to every row of the stability table.

Throughout each smaller interval, the absolute derivative of the oriented integral exceeds $10^{-39}$. The [analytic transfer](paper/hyperbolicity.tex) bounds the error between this derivative and the log multiplier divided by $\varepsilon$ by less than $10^{-41}$ at a fixed point, using the same traversal count. Hence the multiplier differs from one. The [numerical bounds](python/transfer.py) and Lean checks support this argument. The full analytic proof has not been formalized in Lean or independently peer-reviewed.

## Pairwise disjointness

[Lean](lean/Pairs.lean), [Julia](julia/pairs.jl) and [Python](python/pairs.py) enumerate all **435 unordered pairs** of open energy brackets. The [report](data/pairs.csv) lists two one-based bracket indices in table order and the separation reason. Within a family, indices increase with energy.

| Reason | Pairs | Why the two selected cycles are distinct |
|---|---:|---|
| `gap` | 381 | Disjoint collars preserve the order of the barriers. |
| `touch` | 44 | Adjacent regions share only a transverse boundary. Different families lie in separate annuli. |
| `rectangle` | 10 | Pocket and Outer overlap in energy on opposite sides of a nonnegative-energy boundary. |

Lean and Julia check the signs of the quartic Bernstein coefficients on the rectangle boundary. Python uses interval subdivision and a bound on the base. CI compares every row and checks that every index pair occurs exactly once. The proof uses disjoint trapping interiors for the full certified interval. No numerical distance between perturbed trajectories is claimed.

## Repository guide

| Directory | Contents |
|---|---|
| [paper/](paper/) | [Compiled paper](paper/main.pdf), LaTeX source and error estimates |
| [docs/](docs/) | Interactive phase portrait and static figure |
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
julia --startup-file=no julia/sections.jl
julia --startup-file=no julia/verify.jl
python -m python.epsilon
julia --startup-file=no julia/epsilon.jl
python -m python.hyperbolic
julia --startup-file=no julia/hyperbolic.jl
python python/transfer.py
python lean/bind.py
(cd lean && lake build && lake env lean Audit.lean > .lake/actual.txt && diff -u expected.txt .lake/actual.txt)
python -m python.pairs | diff -u data/pairs.csv -
julia --startup-file=no julia/pairs.jl | diff -u data/pairs.csv -
(cd lean && lake env lean --run Report.lean) | diff -u data/pairs.csv -
```

* [mpmath.iv](python/sections.py) checks monotonic sections, energy coverage, rectangle walls and the ordered sign table, and [FLINT](python/critical.py) uses rational elimination and certified root isolation to exclude obstructing critical values. Independently, [Julia](julia/sections.jl) verifies all five sections via exact rational Bernstein coefficients and all critical points via an exact rational Sturm sequence over `BigInt`.
* [Python / Arb](python/verify.py) and [Julia / BigInt](julia/verify.jl) independently check the same 7,818 arcs, vertex brackets, graph residuals, orientation, joins, integral error budgets and final signs. [Mutation tests](tests/test_verify.py) exercise rejection of a wrong vertex, polynomial or sign.
* [Lean 4](lean/Cubic30.lean) checks ordered alternation, counts, parameter bounds, the radial monomial weight and numerical error inequalities. [Input binding](lean/bind.py) compares the Lean integers to the exact data. The analytic barrier argument and integral evaluation are outside the Lean formalization.
* To build the [note](paper/main.tex), run `cd paper` and `pdflatex main.tex` twice.

## Certificate format

[levels.tsv](data/levels.tsv) lists family, original energy and expected sign. [arcs.txt.gz](data/arcs.txt.gz) contains ASCII rows of integers, grouped cyclically by zero-based level index. Each row is

```text
index  independent_coordinate  x  y  c0  c1  ...  cn
```

The coordinate flag is 0 for x and 1 for y. Divide the vertex coordinates and coefficients by $10^{115}$. Each arc starts at its listed nominal vertex and ends at the next vertex with wraparound. Interpolate the independent coordinate linearly on $[-1,1]$ and approximate the other by the polynomial with ascending coefficients. Far uses both coordinates scaled by $10^{-18}$. The checkers prove that nearby exact arcs exist without assuming the approximations are correct. No search program or external dataset is required.

## Credit and license

Based on Alex Gerko, [*A rational planar cubic vector field with exactly 30 limit cycles*](https://hexagonmath.org/2612.01066v1), Hexagon 2612.01066v1, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The coefficients, verification method and exposition have been changed. ChatGPT (OpenAI) assisted with the computations, verification software and writing. Original software is released under the [MIT license](LICENSE).

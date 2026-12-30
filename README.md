# How quickly can locally thermal spins become orthogonal?

A pure state of n spins passes every infinite-temperature test on k sites when each k-spin marginal is exactly maximally mixed. In the uniform field H = Σ Zᵢ, with ℏ = 1, the shortest possible time to an orthogonal state is **Θ(√(k/n))** for 2 ≤ k ≤ 10⁻⁴ n and sufficiently large n.

Every admissible state already has energy variance n at k = 2. The extra speed restriction comes from the higher moments. To meet it, select a binary code with large primal and dual distances and change its probabilities while preserving all the low-order marginals. A positive density with an exact zero of the return amplitude exists by a separation argument. Taking square roots gives pure amplitudes.

| Test | Implication |
|---|---|
| One-spin marginals | A GHZ state can reach orthogonality at π/(2n). |
| Two through k spins | No allowed state reaches a zero before 0.1√(2 floor(k/2)/n). |
| Construction in the stated asymptotic range | Some allowed state has a zero at 5√(k/n). |

The construction is existential. It gives neither an efficient preparation algorithm nor a result for every possible linear fraction k/n. A separate 16-spin example makes the role of purity explicit.

## Can the first orthogonal image store a readable bit?

Fix a pulse time t. Choose a pure state with every pair maximally mixed and encode a fair bit as that state or its first orthogonal image. After independent depolarization of retention r, make one collective measurement. For zₙ = √(2 ln n), r√n − zₙ → x and t zₙ → c > 0, the best success tends to **½ + Φ(x) [Φ(c) − ½]**, where Φ is the standard normal CDF.

[A quadratic clock](science/clock.md) on O(ln n) spins sets the first zero exactly. A parity array on the rest carries the signal. [Locally Thermal Memory](https://github.com/GoGoKo699/Locally-Thermal-Memory/blob/b93e93856637448f91aec46245b1587ffcbe7ac3/science/orbit.md) proves optimality and gives a binary measurement that matches the hidden word coarsely enough to preserve the transverse vote. This fixes the pulse time independently of the storage noise.

## Read the argument

1. [Local thermality in a uniform field](science/field.md)
2. [A zero-free interval from matched moments](science/proof.md)
3. [Choosing a support without low-frequency aliases](science/code.md)
4. [Positive weights and pure amplitudes](science/lift.md)

[Learning route and 30 milestones](learning/README.md) · [Sources and scope](references/RELATED_WORK.md) · [Reading guide](llms.txt)

## Reproduce the checks

Run [the test program](verification/check.py) from the repository root with Python 3.10 or later and the standard library.

~~~sh
python3 -B verification/check.py
python3 -B verification/check_clock.py
~~~

The [clock check](verification/README.md) tests both quadratic families and the data arrays at lengths 8 through 64. The original test enumerates 32 words, the three-spin marginals and a failing four-spin marginal. It checks magnetizations ±4 and distance 8 independently of the asymptotic argument.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).

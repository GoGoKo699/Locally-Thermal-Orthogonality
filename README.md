# How quickly can locally thermal spins become orthogonal?

A pure state of n spins passes every infinite-temperature test on k sites when each k-spin marginal is exactly maximally mixed. In the uniform field H = Σ Zᵢ, with ℏ = 1, the shortest possible time to an orthogonal state is **Θ(√(k/n))** for 2 ≤ k ≤ 10⁻⁴ n and sufficiently large n.

Every admissible state already has energy variance n at k = 2. The extra speed restriction comes from the higher moments. To meet it, select a binary code with large primal and dual distances and change its probabilities while preserving all the low-order marginals. A positive density with an exact zero of the return amplitude exists by a separation argument. Taking square roots gives pure amplitudes.

| Test | Implication |
|---|---|
| One-spin marginals | A GHZ state can reach orthogonality at π/(2n). |
| Two through k spins | No allowed state reaches a zero before 0.1√(2 floor(k/2)/n). |
| Construction in the stated asymptotic range | Some allowed state has a zero at 5√(k/n). |

The construction is existential. It gives neither an efficient preparation algorithm nor a result for every possible linear fraction k/n. A separate 16-spin example makes the role of purity explicit.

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
~~~

The test enumerates 32 words, the three-spin marginals and a failing four-spin marginal. It checks magnetizations ±4 and distance 8 independently of the asymptotic argument.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).

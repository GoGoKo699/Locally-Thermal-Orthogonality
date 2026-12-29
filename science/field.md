# Local thermality in a uniform field

For a computational word x define S(x) = Σᵢ (−1)^{xᵢ}. Evolution under H = Σᵢ Zᵢ at time t multiplies its amplitude by exp(−itS(x)). For a normalized pure state with squared amplitudes p the return amplitude is therefore the characteristic function Eₚ exp(−itS). A zero is equivalent to orthogonality. Minimize the first positive zero over pure states with all marginals on up to k sites equal to identity divided by their dimension, assigning infinite time if there is no zero.

On the diagonal this constraint means that all sets of at most k bits are independent and uniform. Every power Sʲ of degree j ≤ k consequently has the same expectation as on the uniform cube. At k ≥ 2 the mean and variance are 0 and n. The converse implication from diagonal uniformity to quantum uniformity fails. Taking square roots of the uniform cube law gives the product of plus spins.

## A small exact example

Index 16 sites by the binary vectors v of length four. Use all 32 words indexed by four-bit a and single bit b,

    x(v) = v₁v₂ + v₃v₄ + a·v + b   (mod 2).

Take their uniform coherent superposition. Any nonzero difference is affine and has weight 8 or 16. Distinct occupied words thus cannot contribute a local off-diagonal term on three spins. For any three distinct v the augmented vectors (v,1) are linearly independent over the binary field. Their final coordinate excludes odd dependencies and distinctness excludes pairs. Hence the three-bit observations are uniform.

Each two-variable sign sum for a quadratic term plus linear corrections has magnitude 2, so S is ±4, equally often by b. The return amplitude cos(4t) vanishes first at π/8. Four corners of an affine plane have dependent augmented vectors. They fail the four-spin test. This example illustrates the mechanism outside the conservative asymptotic range.

---

[Overview](../README.md) · [A zero-free interval from matched moments](proof.md) · [References](../references/RELATED_WORK.md)

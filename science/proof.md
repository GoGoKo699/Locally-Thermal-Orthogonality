# A zero-free interval from matched moments

Let ℓ = 2 floor(k/2). For the independent sign sum S₀, the characteristic function is cos(t)ⁿ. Subtract the Taylor expansion through ℓ−1 from each characteristic function. Those polynomials match. The integral remainder of exp(−iy) has modulus at most |y|^ℓ/ℓ!, and the two absolute ℓ-th moments coincide. Thus the discrepancy is at most

    2 |t|^ℓ E S₀^ℓ / ℓ! ≤ 2 (e |t| √(n/ℓ))^ℓ.

Indeed the even moment counts tuples with every index repeated evenly. Pairing the positions overcounts these tuples by at most the bound (ℓ−1)!! n^(ℓ/2), and ℓ! ≥ (ℓ/e)^ℓ.

For |t| ≤ 0.1√(ℓ/n), log cos t ≥ −t² by integration of tan t ≤ 2t for positive t in this interval. The benchmark is at least exp(−0.01ℓ), larger than 2(0.1e)^ℓ for every ℓ ≥ 2. No cancellation is possible. This bound needs only diagonal uniformity.

At k = 1 the superposition of the all-zero and all-one words with equal amplitudes has maximally mixed single spins for n ≥ 2 and return amplitude cos(nt). The distinction is physical. At k = 2 extreme energy distributions already conflict with the variance constraint.

---

[Local thermality in a uniform field](field.md) · [Choosing a support without low-frequency aliases](code.md) · [References](../references/RELATED_WORK.md)

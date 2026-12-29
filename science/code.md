# Choosing a support without low-frequency aliases

Set t = 5√(k/n), m = floor(n/2) and 2 ≤ k ≤ 10⁻⁴ n. Write χ_A(x) = (−1) raised to the parity on A. Select a uniform binary linear subspace C of dimension m containing the all-one word. Then complementing all bits preserves C.

**Distance.** For any nontrivial word outside the span of the all-one word, inclusion probability is (2^(m−1)−1)/(2^(n−1)−1), by passing to the quotient. Its dual C⊥ is uniform of dimension n−m inside the even-weight hyperplane. Inclusion probability for a nonzero even word is (2^(n−m)−1)/(2^(n−1)−1), and for an odd word it is zero. Both bounds are at most 4·2^(−n/2). The probability either distance is ≤ 4k is bounded by

    8·2^(−n/2) exp(n h(4k/n)),

where h(p) = −p ln p − (1−p) ln(1−p). The binomial count bound follows by weighting each word of weight at most np by its Bernoulli-p probability, at least exp(−nh(p)). This failure probability tends to zero uniformly.

**Fourier control.** For u=t or 2t, F_u = exp(iuS) has coefficient (i sin u)^|A| (cos u)^(n−|A|) at A. Its coefficient against χ_A on uniform C instead sums all cube coefficients in A+C⊥ by orthogonality. The expected *sum of absolute errors* over |A| ≤ k is at most

    4·2^(−n/2) exp(n h(k/n)) (|cos u|+|sin u|)ⁿ.

To see this, expand the alias sum and apply the dual membership bound to each nonzero shift before taking the outer sum. Since 0 ≤ u ≤ 0.1, the last factor is ≤ exp(0.1n). The whole expression is O(exp(−0.24n)). By Markov's inequality fix one code satisfying both distance constraints and errors ≤ exp(−0.1n) for both u.

Write f=cos(tS) on C and P for the orthogonal projection onto the real span V of characters of weights at most k. They are orthonormal because the dual distance exceeds 2k. On the cube the sum of squared low-degree coefficients of F_t is the lower tail of Bin(n,sin²t) through k. Its mean μ ≥ 24k follows from sin t ≥ t−t³/6. Exponential Markov applied to exp(−sX) with s=ln(μ/k) bounds that tail by exp(−μ+k+k ln(μ/k)) ≤ exp(−18k). Taking real parts and adding the alias error gives

    ‖Pf‖₂ ≤ exp(−9k) + exp(−0.1n) = δ.

In particular |E f| ≤ δ. Since cos(2t) is positive, the double-angle identity and the other alias bound imply E f² ≥ 0.49. All subsequent expectations are uniform on C.

---

[A zero-free interval from matched moments](proof.md) · [Positive weights and pure amplitudes](lift.md) · [References](../references/RELATED_WORK.md)

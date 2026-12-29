# Positive weights and pure amplitudes

Every g in V has a degree-k multilinear extension to the sign cube. Its second and fourth moments agree exactly on C and the cube by the distance of C⊥. On the cube the fourth norm is at most 3^(k/2) times the second. Here is a direct proof. Split g=a+xb in the last sign x. The degrees are at most k and k−1. The fourth moment is E(a⁴+6a²b²+b⁴). By induction and Cauchy it is bounded by

    3^(2k) (A² + 2AB + B²/9) ≤ 3^(2k) (A+B)²,

where A=E a² and B=E b². Constants start the induction. Interpolation ‖g‖₂ ≤ ‖g‖₁^(1/3) ‖g‖₄^(2/3) now gives ‖g‖₂ ≤ 3^k ‖g‖₁ on C.

Suppose ‖f−g‖₁ were below 1/4. Then ‖g‖₁ ≤ 5/4. Testing the difference against f, bounded by one, yields

    ‖f−g‖₁ ≥ E f² − |E fg| ≥ 0.49 − (5/4) 3^k δ > 1/4.

The last strict inequality holds uniformly in the stated range for large n. Thus f is separated from V in mean absolute deviation.

By finite-dimensional norm duality, a norm-one functional attaining the quotient norm of f modulo V lifts to a real function b with |b| ≤ 1, E bg = 0 for g in V and E bf ≥ 1/4. Equivalently take the dual of the linear program minimizing mean absolute error. Average b with its complement image. This preserves the inequalities because V is complement invariant and f is even under S ↦ −S.

Use density w = 1 − b (E f)/(E bf) relative to uniform C. It is at least 1−4δ, integrates to one, preserves all degree-k moments and has E wf = 0. Complement symmetry makes E w sin(tS) zero too. Form the pure state with amplitude √(w(x)/|C|) on C and zero elsewhere. Low-degree characters enforce every required diagonal marginal. A local off-diagonal entry on at most k spins would require two supported words coinciding outside those spins. The distance of C rules this out.

Consequently a pure admissible state is orthogonal by time 5√(k/n). Combined with the zero-free interval this establishes the order of the earliest zero. Neither the leading constant nor an efficient circuit for finding the code and its weights follows from separation.

---

[Choosing a support without low-frequency aliases](code.md) · [Learning route](../learning/README.md) · [References](../references/RELATED_WORK.md)

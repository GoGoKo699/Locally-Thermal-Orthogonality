# Learning route · How quickly can locally thermal spins become orthogonal?

## From the source to the problem

Michael A. Nielsen and Isaac L. Chuang, [*Quantum Computation and Quantum Information*](https://assets.cambridge.org/97811070/02173/toc/9781107002173_toc.pdf), 10th anniversary edition.

Sections 2.1.3 and 2.2.2 turn a product of Z eigenvectors into a single energy label S. Section 2.4.3 gives the partial trace. In that formula a local coherence survives only when two strings agree on the discarded sites. Apply this to the 16-site example before passing to the code. The new ingredient beyond the partial trace is a positive choice of probabilities that annihilates one oscillatory test without changing local observations.

## Thirty milestones

The field and local observations fix the moment problem. More steps are needed for the simultaneous classical and quantum requirements. The first 11 build the background. The remaining 19 develop the argument. Read each step after the one above it. The links give the derivations and any additional dependencies.

### Background and preliminaries

**M01 · Which local energies occur?** Identify the two Z eigenvalues. [Local thermality in a uniform field](../science/field.md)

**M02 · How do energies compose?** Sum the signs into magnetization S. [Local thermality in a uniform field](../science/field.md)

**M03 · What counts as a return zero?** Connect the pure overlap to orthogonality. [Local thermality in a uniform field](../science/field.md)

**M04 · Which phases matter?** Remove the initial amplitude phases from the overlap. [Local thermality in a uniform field](../science/field.md)

**M05 · What does local thermality mean?** Demand identity on each tested subsystem. [Local thermality in a uniform field](../science/field.md)

**M06 · Which measurements see the diagonal?** Recover uniform bit strings on every small set. [Local thermality in a uniform field](../science/field.md)

**M07 · What can a diagonal test miss?** Contrast coherent plus spins with the uniform mixture. [Local thermality in a uniform field](../science/field.md)

**M08 · Why use code distance?** Exclude pairs that agree outside a retained subsystem. [Local thermality in a uniform field](../science/field.md)

**M09 · Which distance controls moments?** Use dual characters to recognize classical uniformity. [Local thermality in a uniform field](../science/field.md)

**M10 · How can these tests coexist?** Check the affine family on 16 sites. [Local thermality in a uniform field](../science/field.md)

**M11 · What remains adjustable?** Separate low-degree expectations from the full return amplitude. [Local thermality in a uniform field](../science/field.md)

### Narrative and innovation

**M12 · How far do moments match?** Reduce powers of the sign sum to local monomials. [A zero-free interval from matched moments](../science/proof.md)

**M13 · What scale does variance predict?** Recognize why the second moment cannot use growing k. [A zero-free interval from matched moments](../science/proof.md)

**M14 · Why truncate at an even degree?** Bound the absolute remainder by a matched moment. [A zero-free interval from matched moments](../science/proof.md)

**M15 · How large can that moment be?** Overcount the even tuples by pairings. [A zero-free interval from matched moments](../science/proof.md)

**M16 · Which times cannot give zero?** Compare the remainder with the independent cosine power. [A zero-free interval from matched moments](../science/proof.md)

**M17 · Why include the all-one vector?** Preserve the pairing of opposite magnetizations. [Choosing a support without low-frequency aliases](../science/code.md)

**M18 · Can both distances be large?** Count low-weight bad words in the space and dual. [Choosing a support without low-frequency aliases](../science/code.md)

**M19 · Which frequencies coincide?** Identify the dual coset behind each alias. [Choosing a support without low-frequency aliases](../science/code.md)

**M20 · Why control two arguments?** Recover the first and second moments of the cosine. [Choosing a support without low-frequency aliases](../science/code.md)

**M21 · How much low degree remains?** Read the binomial tail as a squared Fourier norm. [Choosing a support without low-frequency aliases](../science/code.md)

**M22 · How is a single support selected?** Combine the distance event and both alias controls. [Choosing a support without low-frequency aliases](../science/code.md)

**M23 · What controls the fourth moment?** Split off one sign and bound the cross term. [Positive weights and pure amplitudes](../science/lift.md)

**M24 · Why require distance beyond four times k?** Transfer the fourth moment to the code. [Positive weights and pure amplitudes](../science/lift.md)

**M25 · Which norm matters for positivity?** Turn a mean absolute error into a bounded dual functional. [Positive weights and pure amplitudes](../science/lift.md)

**M26 · Why is the separation substantial?** Test an approximating polynomial against the cosine. [Positive weights and pure amplitudes](../science/lift.md)

**M27 · How do weights stay nonnegative?** Compare the initial bias with the dual correlation. [Positive weights and pure amplitudes](../science/lift.md)

**M28 · Why is the sine harmless?** Symmetrize the certificate under complementation. [Positive weights and pure amplitudes](../science/lift.md)

**M29 · How does the distribution become a state?** Take square roots and verify both marginal conditions. [Positive weights and pure amplitudes](../science/lift.md)

**M30 · Which speed limit follows?** Combine the exact zero and forbidden interval at growing k. [Positive weights and pure amplitudes](../science/lift.md)

[Overview](../README.md) · [Research sources](../references/RELATED_WORK.md) · [Finite checks](../verification/check.py)

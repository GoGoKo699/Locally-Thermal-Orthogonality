# Learning route · How quickly can locally thermal spins become orthogonal?

## From the source to the problem

Michael A. Nielsen and Isaac L. Chuang, [*Quantum Computation and Quantum Information*](https://assets.cambridge.org/97811070/02173/toc/9781107002173_toc.pdf), 10th anniversary edition.

Sections 2.1.3 and 2.2.2 turn a product of Z eigenvectors into a single energy label S. Section 2.4.3 gives the partial trace. In that formula a local coherence survives only when two strings agree on the discarded sites. Apply this to the 16-site example before passing to the code. The new ingredient beyond the partial trace is a positive choice of probabilities that annihilates one oscillatory test without changing local observations.

## From a return zero to a readable bit

Read [the clock construction](../science/clock.md) after the 16-site example. The new question fixes a time t and asks how well we can tell the starting state from its first orthogonal image after both pass through the same noise.

**Try a second set of 32 words.** On the 16 sites indexed by two binary pairs i and j, add every affine function to i₁j₁ + i₂j₂ modulo two. Now repeat with i₂j₂ alone. The first family has equal counts at magnetizations ±4. The second has 24 zeros and four words at each of ±8. At t = π/6 their return amplitudes are −1/2 and 5/8. Giving the first family probability 5/9 and the second 4/9 makes the combined return zero. Use square roots of the individual word probabilities as amplitudes. The nearest words across the two families differ on four sites, so even a pair cannot see their coherence.

**Follow the bit through the channel.** John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/), Cambridge University Press, 2018, gives the tools. Section 2.1.3 explains reductions. Check a pair in the clock, a pair in the X array and a pair straddling the two blocks. Section 2.2 describes channels. For each spin, depolarization keeps a fraction r of the Bloch vector. The clock fixes the first zero. We can discard it at readout and use the other m spins.

**What does the measurement preserve?** In the frame halfway between the two orientations, a noisy word has mean aligned X score r√m cos t and mean transverse Y score ±r√m sin t, each normalized by √m. Measuring each X individually loses the sign. Instead the receiver projects onto a unique coarse match and tests the aligned Y sign within that branch, guessing on failure or a tie. Section 2.3 lets us describe the entire procedure by two effects. Only the bit leaves the receiver.

In §3.1.1, Theorem 3.4 gives the best fair-bit success as 1/2 + ‖ρ₀ − ρ₁‖₁/4 for the two noisy states. At zero polarization they coincide. At full polarization orthogonality makes the trace norm two. The clock and array explain how to retain information between those extremes.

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

**M10 · How can these tests coexist?** Check the affine family on 16 sites and compare [the two quadratic families](../science/clock.md). [Local thermality in a uniform field](../science/field.md)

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

**M29 · How does the distribution become a state?** Take square roots and verify both marginal conditions. Repeat with [unequal family weights](../science/clock.md). [Positive weights and pure amplitudes](../science/lift.md)

**M30 · Which speed limit follows?** Combine the exact zero and forbidden interval at growing k. Contrast this with prescribing t at k = 2 and deriving the [noisy readout limit](https://github.com/GoGoKo699/Locally-Thermal-Memory/blob/b93e93856637448f91aec46245b1587ffcbe7ac3/science/orbit.md). [Positive weights and pure amplitudes](../science/lift.md)

[Overview](../README.md) · [Research sources](../references/RELATED_WORK.md) · [Finite checks](../verification/README.md)

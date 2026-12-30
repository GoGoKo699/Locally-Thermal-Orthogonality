# Reproduce the finite checks

Run both scripts from the repository root with Python 3.10 or later and the standard library. Leave assertions enabled.

~~~sh
python3 -B verification/check.py
python3 -B verification/check_clock.py
~~~

## The 16-spin example

[The original check](check.py) enumerates 32 words at magnetizations ±4. It verifies distance eight and uniformity on every triple, then exhibits a four-site test that fails. The [moment bound](../science/proof.md) addresses the general case.

## Two quadratic families

[The clock check](check_clock.py) labels the q² sites by pairs of binary vectors i and j. It adds every affine function to the binary dot product i·j and repeats after deleting the first product of bits. The script tests every pair of sites in each family, distances within and across families, and all magnetization counts.

| q | Nearest distance within either family | Nearest distance across families | Full quadratic | One product deleted |
| --- | --- | --- | --- | --- |
| 4 | 8 | 4 | 16 each at ±4 | 24 at zero, 4 each at ±8 |
| 8 | 32 | 16 | 64 each at ±8 | 96 at zero, 16 each at ±16 |

For each q, the script sets qt/π to 0.5, 0.625, 0.75, 0.875 and 0.99. These choices make q the least power of two at least π/(2t). The weight λ on the full quadratic is chosen from the target time. The enumerated spectra give an independent check of the return and its derivative at 256 points through t. The endpoint tolerance is 10⁻¹⁴.

## The X array

For every length m from 8 through 64, the script takes the least power of two Q exceeding m. It uses all binary columns with leading bit one, then fills from the nonzero columns with leading bit zero. It checks all pair counts, minimum distance at least m/4 and the Parseval identity for the word overlaps. At angles 0.1 and π/8 it also compares the direct sum over ordered word pairs with the single sum obtained by linearity, after dividing out the diagonal cosine power.

The [clock proof](../science/clock.md) rules out earlier zeros even between grid points and treats growing registers. The scripts do not simulate the asymptotic collective measurement.

[Overview](../README.md) · [Worked example](../learning/README.md)

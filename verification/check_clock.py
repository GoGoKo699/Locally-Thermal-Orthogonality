"""Finite clock and X-array checks. Python 3.10+, standard library.

Enumerate both quadratic cosets for q = 4, 8 and parity arrays of
lengths 8 through 64. Angle grids illustrate the first-zero argument.
They do not prove monotonicity or the asymptotic readout limit.
"""
from collections import Counter
from itertools import combinations, product
from math import cos, fsum, pi, sin, tan


def parity(x):
    return x.bit_count() % 2


def check_pairs(rows, length):
    for i, j in combinations(range(length), 2):
        counts = Counter(((w >> i) & 1, (w >> j) & 1) for w in rows)
        assert len(counts) == 4 and set(counts.values()) == {len(rows) // 4}


def clock(q):
    n = q * q

    def coset(mask):
        # Sites (i,j), affine terms b + u.i + v.j, quadratic i.j on mask.
        return [sum((b ^ parity(u & i) ^ parity(v & j) ^ parity(mask & i & j))
                    << (q * i + j) for i, j in product(range(q), repeat=2))
                for b, u, v in product(range(2), range(q), range(q))]

    full, reduced = coset(q - 1), coset(q - 2)
    for rows in (full, reduced):
        check_pairs(rows, n)
        assert min((a ^ b).bit_count() for a, b in combinations(rows, 2)) == n // 2
    assert min((a ^ b).bit_count() for a in full for b in reduced) == n // 4

    spectra = [Counter(n - 2 * w.bit_count() for w in rows)
               for rows in (full, reduced)]
    assert spectra[0] == {q: n, -q: n}
    assert spectra[1] == {2*q: n//4, -2*q: n//4, 0: 3*n//2}

    for fraction in (0.5, 0.625, 0.75, 0.875, 0.99):
        t = fraction * pi / q
        g = (3 + cos(2*q*t)) / 4
        lam = g / (g - cos(q*t)) if fraction > 0.5 else 1.0
        assert 0.5 < lam <= 1
        law = [(z, weight * count / (2*n))
               for weight, spectrum in zip((lam, 1-lam), spectra)
               for z, count in spectrum.items()]
        previous = 1.0
        for k in range(1, 257):
            s = k * t / 256
            amplitude = fsum(p * cos(z*s) for z, p in law)
            assert fsum(-p * z * sin(z*s) for z, p in law) < 0
            assert amplitude < previous
            assert (amplitude > 0 if k < 256 else abs(amplitude) < 1e-14)
            previous = amplitude
    print(f"q={q}, minimum distance {n//4}, spectra {list(map(dict, spectra))}")


def array(m):
    half = 1 << (m.bit_length() - 1)
    columns = list(range(half, 2*half)) + list(range(1, m-half+1))
    rows = [sum(parity(u & v) << i for i, v in enumerate(columns))
            for u in range(2*half)]
    check_pairs(rows, m)
    distances = [w.bit_count() for w in rows]
    assert min((a ^ b).bit_count() for a, b in combinations(rows, 2)) >= half // 2
    assert half // 2 >= m / 4
    assert sum((m - 2*d)**2 for d in distances) == len(rows) * m  # Parseval

    # Compare the double sum in the X basis with its linear-code reduction.
    for s in (0.1, pi/8):
        z = -1j * tan(s)
        ratio = sum(z**d for d in distances)
        direct = sum(z**((a ^ b).bit_count()) for a in rows for b in rows) / len(rows)
        assert abs(ratio - direct) < 1e-12
        assert abs(ratio - 1) <= (len(rows) - 1) * abs(z)**(half // 2) + 1e-14
        assert (len(rows) - 1) * abs(z)**(half // 2) < 1


if __name__ == "__main__":
    for order in (4, 8):
        clock(order)
    for length in range(8, 65):
        array(length)
    print("Clock angles and parity arrays of lengths 8 through 64 passed.")

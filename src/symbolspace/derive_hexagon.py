"""Derive the hexagon integrability conditions from the letters themselves.

This is an independent route to the conditions, and a check on the
D6Integrability matrix in Dmatrices.m. Everything here comes from
arXiv:2005.06735 itself:

- the momentum-twistor matrix for six particles, eq. (90), with three free
  variables x1, x2, x3 (column j is the twistor Z_j);
- the letters a_1, m_1, y_1 as ratios of four-brackets <ijkl> = det(Z_i Z_j
  Z_k Z_l), eq. (19), and the other two of each kind from the shift
  Z_m -> Z_{m-2i} stated under eq. (19).

For a letter phi, d log(phi) = sum_i A_i(phi) dx_i. A combination
sum c[p, q] F^{p, q} of double coproducts is integrable exactly when
sum c[p, q] d log(p) ^ d log(q) = 0. We evaluate the three components of
each wedge product at random rational points, exactly (Python fractions);
the integrable combinations are the null space of that matrix and the
conditions are its row space. Overall signs of letters do not matter,
because d log(-phi) = d log(phi).

A second letter set, `letters_y`, uses the y-variables of the earlier
hexagon papers (u = y_u (1-y_v)(1-y_w) / ((1-y_u y_v)(1-y_u y_w)) and
cyclic) together with a = u/(v w), m_u = 1 - 1/u (footnote 4 of the
paper). It is used only as a further check that both routes give the same
conditions.
"""

from __future__ import annotations

import random
from fractions import Fraction

import sympy as sp

from .dmatrices import LETTERS


def letters_twistor():
    """Letters in LETTERS order as sympy expressions in (x1, x2, x3)."""
    x1, x2, x3 = sp.symbols("x1 x2 x3")
    Z = sp.Matrix([
        [-1, 0, 0, 0, 1, 1 + x1],
        [0, 1, 0, 0, 1 + x2, 1 + x2 + x1 * x2],
        [0, 0, -1, 0, 1 + x3 + x2 * x3, 1 + x3 + x2 * x3 + x1 * x2 * x3],
        [0, 0, 0, 1, 1, 1],
    ])

    def bracket(shift, i, j, k, l):
        cols = [(m - 1 - shift) % 6 for m in (i, j, k, l)]
        return Z[:, cols].det()

    a, m, y = [], [], []
    for s in (0, 2, 4):
        B = lambda *ijkl: bracket(s, *ijkl)  # noqa: E731
        a.append(B(1, 2, 4, 5) ** 2 * B(3, 4, 5, 6) ** 2 * B(6, 1, 2, 3) ** 2
                 / (B(1, 2, 3, 4) * B(2, 3, 4, 5) * B(3, 4, 5, 6)
                    * B(4, 5, 6, 1) * B(5, 6, 1, 2) * B(6, 1, 2, 3)))
        m.append(B(1, 3, 5, 6) * B(2, 3, 4, 6) / (B(1, 2, 3, 6) * B(3, 4, 5, 6)))
        y.append(B(1, 3, 4, 5) * B(2, 4, 5, 6) * B(1, 2, 3, 6)
                 / (B(1, 2, 3, 5) * B(1, 2, 4, 6) * B(3, 4, 5, 6)))
    return (x1, x2, x3), a + m + y


def letters_y():
    yu, yv, yw = sp.symbols("yu yv yw")

    def cyc(e):
        return e.subs({yu: yv, yv: yw, yw: yu}, simultaneous=True)

    u = yu * (1 - yv) * (1 - yw) / ((1 - yu * yv) * (1 - yu * yw))
    v = cyc(u)
    w = cyc(v)
    return (yu, yv, yw), [u / (v * w), v / (w * u), w / (u * v),
                          (u - 1) / u, (v - 1) / v, (w - 1) / w, yu, yv, yw]


def dlog_functions(variables, letters):
    """For each letter, three plain functions giving d log(letter)/d var."""
    out = []
    for e in letters:
        num, den = sp.fraction(sp.factor(e))
        comps = []
        for v in variables:
            d = sp.together(sp.diff(num, v) / num - sp.diff(den, v) / den)
            comps.append(sp.lambdify(variables, d, modules=[{}]))
        out.append(comps)
    return out


def wedge_rows(which="twistor", npoints=12, seed=12345):
    """Rows over the 81 pairs (p, q): components of sum c dlog p ^ dlog q."""
    variables, letters = letters_twistor() if which == "twistor" else letters_y()
    assert len(letters) == len(LETTERS)
    dl = dlog_functions(variables, letters)
    rng = random.Random(seed)
    rows = []
    for _ in range(npoints):
        pt = [Fraction(rng.randint(2, 97), rng.randint(101, 199)) for _ in range(3)]
        A = [[Fraction(f(*pt)) for f in comps] for comps in dl]
        for i, j in ((0, 1), (0, 2), (1, 2)):
            row = {}
            for p_ in range(9):
                for q in range(9):
                    val = A[p_][i] * A[q][j] - A[p_][j] * A[q][i]
                    if val:
                        row[(p_, q)] = val
            rows.append(row)
    return rows


def rows_mod_p(rows, p):
    """Fraction rows {(x, y): value} -> rows {x*9 + y: value mod p}."""
    out = []
    for r in rows:
        out.append({x * 9 + y: (v.numerator * pow(v.denominator, p - 2, p)) % p
                    for (x, y), v in r.items()})
    return out


def integrability_rows(p, which="twistor"):
    """A reduced basis of the derived conditions, as {(x, y): value mod p} rows."""
    from . import modp
    piv = modp.rref(modp.echelon(rows_mod_p(wedge_rows(which), p), p), p)
    return [{divmod(c, 9): v for c, v in piv[k].items()} for k in sorted(piv)]

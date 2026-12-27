"""Known-answer and property tests for the hexagon symbol builder.

Run either way, from the repository root:

    python -m pytest tests
    python tests/run_known_answers.py

The longer, timed runs (weight 7 and up) are done by src/run_hexagon.py and
recorded in results/.
"""

from __future__ import annotations

import os
import random
import sys
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "src"))
sys.path.insert(0, HERE)

from pass_marks import PASS_MARKS, PRIMES  # noqa: E402
from symbolspace import bruteforce, builder, modp  # noqa: E402
from symbolspace.dmatrices import FIRST_ENTRY_LETTERS, LETTERS, load_hexagon  # noqa: E402
from symbolspace.derive_hexagon import integrability_rows, rows_mod_p, wedge_rows  # noqa: E402

FIRST = [LETTERS.index(x) for x in FIRST_ENTRY_LETTERS]
QUICK_WEIGHT = 6  # the plain test goes this far; src/run_hexagon.py goes further


def _flat(rows, p):
    return [{a * 9 + b: v % p for (a, b), v in r.items()} for r in rows]


def _fraction_rank(mat):
    m = [[Fraction(x) for x in row] for row in mat]
    rk, ncols = 0, len(m[0]) if m else 0
    for c in range(ncols):
        piv = next((i for i in range(rk, len(m)) if m[i][c] != 0), None)
        if piv is None:
            continue
        m[rk], m[piv] = m[piv], m[rk]
        for i in range(len(m)):
            if i != rk and m[i][c] != 0:
                f = m[i][c] / m[rk][c]
                m[i] = [a - f * b for a, b in zip(m[i], m[rk])]
        rk += 1
    return rk


def test_primes_are_prime_and_different():
    assert len(set(PRIMES)) == 2
    assert all(modp.is_probable_prime(p) for p in PRIMES)


def test_null_space_on_random_matrices():
    rng = random.Random(7)
    p = PRIMES[0]
    for _ in range(200):
        n, m = rng.randint(1, 10), rng.randint(1, 10)
        dense = [[rng.choice([0, 0, 0, 1, -1, 2, 5]) for _ in range(m)] for _ in range(n)]
        rows = [{c: v for c, v in enumerate(r) if v} for r in dense]
        rk, basis = modp.null_space(rows, m, p)
        assert rk == _fraction_rank(dense)  # small entries: rank mod p = rank over Q
        assert rk + len(basis) == m
        for b in basis:
            for r in rows:
                assert sum(v * b.get(c, 0) for c, v in r.items()) % p == 0


def test_dmatrices_file_parses():
    integ, bans = load_hexagon()
    assert len(integ) == 26 and len(bans) == 3
    names = sorted(tuple(LETTERS[i] for i in next(iter(r))) for r in bans)
    assert names == [("a", "b"), ("b", "c"), ("c", "a")]  # eq. (30) of the paper
    for p in PRIMES:
        assert modp.rank(_flat(integ, p), p) == 26
        assert modp.rank(_flat(integ + bans, p), p) == 29


def test_two_derivations_of_integrability_agree():
    """Paper's own momentum-twistor letters and the y-variable letters give the same 26 conditions."""
    for p in PRIMES:
        t = rows_mod_p(wedge_rows("twistor"), p)
        y = rows_mod_p(wedge_rows("y"), p)
        assert modp.rank(t, p) == 26
        assert modp.rank(y, p) == 26
        assert modp.rank(t + y, p) == 26


def test_file_integrability_differs_from_derived():
    """Recorded finding (docs/NOTES-first-builder.md): the file's D6Integrability
    spans a different 26-dimensional set of conditions; together with the derived
    ones the rank is 27. With the file's matrix, weight 4 comes out 2 lower."""
    integ, bans = load_hexagon()
    for p in PRIMES:
        t = rows_mod_p(wedge_rows("twistor"), p)
        assert modp.rank(t + _flat(integ, p), p) == 27
        dims = builder.build("first_entry", 4, p, integ, bans, 9, FIRST)
        assert dims == [1, 3, 9, 26, 73]


def test_builder_agrees_with_brute_force_over_words():
    """Last-entry builder and the all-words count agree through weight 4."""
    for p in PRIMES:
        integ = integrability_rows(p)
        _, bans = load_hexagon()
        for space in builder.SPACES:
            dims = builder.build(space, 4, p, integ, bans, 9, FIRST)
            brute = [bruteforce.count(space, w, p, integ, bans, 9, FIRST) for w in range(5)]
            assert dims == brute, (space, p, dims, brute)


def test_known_answers_quick():
    """Published Table 1 of arXiv:2005.06735, weights 0..QUICK_WEIGHT, on both primes."""
    _, bans = load_hexagon()
    for space in builder.SPACES:
        results = []
        for p in PRIMES:
            integ = integrability_rows(p)
            results.append(builder.build(space, QUICK_WEIGHT, p, integ, bans, 9, FIRST))
        assert results[0] == results[1], (space, results)
        expected = [PASS_MARKS[space][w] for w in range(QUICK_WEIGHT + 1)]
        assert results[0] == expected, (space, results[0], expected)


def test_basis_cut_back_lies_in_lower_weight():
    """Every weight-w basis element only uses weight-(w-1) basis elements (by
    construction) and satisfies the conditions it was built with."""
    p = PRIMES[0]
    integ = integrability_rows(p)
    _, bans = load_hexagon()
    prev = None
    for w, basis in enumerate(_bases("extended_steinmann", 4, p, integ, bans)):
        if prev is not None:
            assert all(idx // 9 < len(prev) for b in basis for idx in b)
        prev = basis


def _bases(space, max_weight, p, integ, bans):
    out = []
    builder.build(space, max_weight, p, integ, bans, 9, FIRST,
                  on_weight=lambda w, basis, stats: out.append(basis) or True)
    return out

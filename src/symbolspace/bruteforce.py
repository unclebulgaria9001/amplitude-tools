"""A second, independent way to count small symbol spaces: over all words.

Unknowns: one coefficient per word (sequence of letters) of length w whose
first letter is allowed. A combination is integrable when, for every pair of
neighbouring positions (i, i+1) and every way of fixing the other letters,
the integrability rows hold on the letters in positions i and i+1. Neighbour
bans are imposed the same way (at every position for the extended Steinmann
space, at position (1, 2) only for the Steinmann space).

This grows like 9^w, so it is only used for small weights, as a check on the
last-entry builder in builder.py.
"""

from __future__ import annotations

import itertools

from . import modp


def count(space, weight, p, integrability, bans, nletters, first_entry):
    if weight == 0:
        return 1
    words = [w for w in itertools.product(range(nletters), repeat=weight) if w[0] in first_entry]
    index = {w: i for i, w in enumerate(words)}
    rows = []
    for pos in range(weight - 1):
        conds = list(integrability)
        if space == "extended_steinmann" or (space == "steinmann" and pos == 0):
            conds += list(bans)
        # fix the other letters
        others = [x for x in range(weight) if x not in (pos, pos + 1)]
        for fixed in itertools.product(range(nletters), repeat=len(others)):
            base = [None] * weight
            for x, l in zip(others, fixed):
                base[x] = l
            for cond in conds:
                row = {}
                for (a, b), c in cond.items():
                    base[pos], base[pos + 1] = a, b
                    i = index.get(tuple(base))
                    if i is not None:
                        row[i] = (row.get(i, 0) + c) % p
                row = {k: v for k, v in row.items() if v}
                if row:
                    rows.append(row)
    rk = modp.rank(rows, p)
    return len(words) - rk

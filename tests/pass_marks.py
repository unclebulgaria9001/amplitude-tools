"""Pass marks: the published numbers our builder must reproduce exactly.

Written down before the first full run, as the repository rules require.

Source
------
arXiv:2005.06735, "The Steinmann Cluster Bootstrap for N=4 Super Yang-Mills
Amplitudes", Table 1, caption: "The dimensions of the hexagon, Steinmann
hexagon, and extended Steinmann hexagon spaces at symbol level."
https://arxiv.org/abs/2005.06735 (read in the arXiv HTML version, v1).

The table has one column per weight, 0 to 13, and three rows.

- "First entry": all integrable symbols in the nine hexagon letters whose
  first entry is a_1, a_2 or a_3 (eq. 22 of the paper). Published for
  weights 0 to 8; "?" from weight 9 on.
- "Steinmann": the same, plus the Steinmann relations (eq. 29): the double
  coproducts F^{a_i, a_{i+1}} vanish in the first two entries only.
  Published for weights 0 to 12; "?" at 13.
- "Ext. Stein.": the same, plus the extended Steinmann relations (eq. 30):
  F^{a_i, a_{i+1}} = 0 for every pair of neighbouring entries.
  Published for weights 0 to 13.

These are symbol-level counts (no beyond-the-symbol constants such as
zeta values), counted over the whole space (not split by symmetry or
parity). They are what a symbol-level builder sees.

Note: the planning document docs/AMPLITUDES-SPEEDUP-TARGET.md lists the
extended Steinmann numbers 340 ... 5,431 as "weights 8 to 14"; the table
itself ends at weight 13, so 5,431 is weight 13. The list below follows
the table.
"""

SOURCE = "arXiv:2005.06735, Table 1 (symbol level), rows 'First entry', 'Steinmann', 'Ext. Stein.'"

# weight -> published dimension
FIRST_ENTRY = {0: 1, 1: 3, 2: 9, 3: 26, 4: 75, 5: 218, 6: 643, 7: 1929, 8: 5897}

STEINMANN = {
    0: 1, 1: 3, 2: 6, 3: 13, 4: 29, 5: 63, 6: 134, 7: 277, 8: 562,
    9: 1117, 10: 2192, 11: 4263, 12: 8240,
}

EXTENDED_STEINMANN = {
    0: 1, 1: 3, 2: 6, 3: 13, 4: 26, 5: 51, 6: 98, 7: 184, 8: 340,
    9: 613, 10: 1085, 11: 1887, 12: 3224, 13: 5431,
}

PASS_MARKS = {
    "first_entry": FIRST_ENTRY,
    "steinmann": STEINMANN,
    "extended_steinmann": EXTENDED_STEINMANN,
}

# The two primes every count is computed with (repository rule: both must agree).
PRIMES = (2147483647, 1073741827)

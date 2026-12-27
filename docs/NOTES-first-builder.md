# Notes on the first builder (plain Python, the "before" version)

Written 27 December 2026. These notes say what was built, what it reproduces, and one thing that did not work as expected: the integrability table shipped with the paper.

## The answer first

The plain Python builder reproduces the published hexagon space sizes exactly, on two different primes, for all three spaces in Table 1 of arXiv:2005.06735 through weight 7 for the first-entry space and through weight 8 for the other two (see the results files in `results/` and the table below).

It does so with integrability conditions worked out from the paper's own letter formulas. With the integrability table from the paper's ancillary file (`D6Integrability` in `Dmatrices.m`), as I read it, the counts come out 2 too low from weight 4 on (73 instead of 75, 27 instead of 29, 24 instead of 26). I'm not sure whether that file has a mistake or whether I have misread a convention in it; the evidence is below.

## What the program computes

- Alphabet: the nine letters a, b, c, m_u, m_v, m_w, y_u, y_v, y_w of eq. (19) of arXiv:2005.06735 (the file `Dmatrices.m` uses the same names and order).
- Weight 1: the first-entry condition, eq. (22): only a, b, c.
- Each next weight: every weight-(w−1) basis member followed by every letter (9 × the previous size unknowns), then keep only the combinations that pass the conditions on the last two places, read at each weight-(w−2) basis member:
  - integrability: 26 conditions on the 81 letter pairs;
  - Steinmann space: also F^{a,b} = F^{b,c} = F^{c,a} = 0, imposed only when building weight 2 (eq. 29: first two places only; later weights inherit it);
  - extended Steinmann space: the same three bans at every weight from 2 on (eq. 30).
- Solving: sparse Gaussian elimination modulo a prime, written out in `src/symbolspace/modp.py`; the null space is the next basis. Primes: 2,147,483,647 and 1,073,741,827.

## What it is checked against

- Pass marks (`tests/pass_marks.py`, committed before the first full run): arXiv:2005.06735, Table 1, "The dimensions of the hexagon, Steinmann hexagon, and extended Steinmann hexagon spaces at symbol level", rows "First entry", "Steinmann" and "Ext. Stein.". These are symbol-level counts over the whole space (no zeta-value constants, no split by symmetry), which is exactly what a symbol builder sees.
- A second, independent count over all words (`src/symbolspace/bruteforce.py`) agrees with the builder through weight 4 for all three spaces.

Note on the plan: `docs/AMPLITUDES-SPEEDUP-TARGET.md` lists the extended Steinmann numbers 340 ... 5,431 as "weights 8 to 14". Table 1 runs from weight 0 to weight 13, so 5,431 is weight 13. The pass marks follow the table.

## The D-matrix finding

What I did:

1. Read `D6Integrability` (26 rows over the 81 pairs, in the order of `coproducts6`) and `D6Steinmann` (3 rows) from `Dmatrices.m`. Both have full rank (26 and 29 together) on both primes.
2. Built the three spaces with those rows. Result, weights 0 to 4:

   | Space | Computed with the file's table | Published |
   |---|---|---|
   | First entry | 1, 3, 9, 26, **73** | 1, 3, 9, 26, 75 |
   | Steinmann | 1, 3, 6, 13, **27** | 1, 3, 6, 13, 29 |
   | Extended Steinmann | 1, 3, 6, 13, **24** | 1, 3, 6, 13, 26 |

   The all-words count gives the same 73, 27, 24, so it is not a builder bug.
3. Worked out the integrability conditions directly: built the letters as ratios of four-brackets from the paper's own momentum-twistor matrix (eq. 90) and letter formulas (eq. 19, with the stated shift Z_m → Z_{m−2i} for the other two of each kind), took d log of each letter in the three variables, and found every combination of letter pairs whose wedge product vanishes, exactly, at 12 random rational points (`src/symbolspace/derive_hexagon.py`). A second route with the y-variables of the earlier hexagon papers and footnote 4 (a = u/(vw), m_u = 1 − 1/u) gives the same 26 conditions.
4. Compared: the derived conditions and the file's conditions each have rank 26, but together rank 27. Exactly four of the file's rows (rows 23 to 26, counting from 1) are not among the derived conditions. All four mix m–m or a–m pairs with y–y pairs. For example, the file's row 25 reads (writing X∧Y for F^{X,Y} − F^{Y,X})

   −m_u∧m_v − y_u∧y_v + y_u∧y_w − y_v∧y_w = 0,

   while the derived condition with the same pairs is

   +m_u∧m_v − y_u∧y_v + y_u∧y_w − y_v∧y_w = 0.

5. Tried every relabelling of the letters that keeps each kind together (all orders of a, b, c; of the three m; of the three y; and every choice of y or 1/y): none makes the file's table match the derived one. A relabelling would not change the counts anyway, and the file's counts are lower.
6. With the derived conditions, every published number reproduced (table below). Nothing was adjusted to get there: the derivation uses only the paper's formulas.

My best three guesses for the cause, most likely first:

1. A sign or labelling slip in the n = 6 part of the published file, confined to the rows with y–y pairs (for example, a y-orientation convention that differs between those rows and the rest). I'm not sure; I have not checked the n = 7 table.
2. A convention in the file I have not understood, such as the conditions being meant for a different but equivalent choice of the y letters. Against this: no relabelling or y ↔ 1/y choice reconciles them, and any honest change of letters would give the published counts, not lower ones.
3. A mistake in my reading of the file. Against this: the parse was checked by hand for the four rows (column positions printed and compared with `coproducts6`), and the other 22 rows agree with the derivation.

The test `test_file_integrability_differs_from_derived` in `tests/test_hexagon.py` keeps this finding visible: if a later copy of the file, or a corrected reading, makes the two agree, that test will fail and this note must be updated.

## Results

Three runs, one space at a time, one Python process at a time, on an AMD Ryzen 9 270 laptop (16 logical processors, 15.3 GB memory, Windows, Python 3.11.9) while another long job was also running. Each run had a budget of 300 seconds for both primes together. Full tables: `results/20261227T012153Z_hexagon_extended_steinmann_derived.md`, `results/20261227T012221Z_hexagon_steinmann_derived.md`, `results/20261227T012255Z_hexagon_first_entry_derived.md`.

Counts are the same on both primes (2,147,483,647 and 1,073,741,827) at every weight, and every one equals the published number.

| Weight | First entry (published) | Steinmann (published) | Extended Steinmann (published) |
|---|---|---|---|
| 0 | 1 (1) | 1 (1) | 1 (1) |
| 1 | 3 (3) | 3 (3) | 3 (3) |
| 2 | 9 (9) | 6 (6) | 6 (6) |
| 3 | 26 (26) | 13 (13) | 13 (13) |
| 4 | 75 (75) | 29 (29) | 26 (26) |
| 5 | 218 (218) | 63 (63) | 51 (51) |
| 6 | 643 (643) | 134 (134) | 98 (98) |
| 7 | 1,929 (1,929) | 277 (277) | 184 (184) |
| 8 | not run | 562 (562) | 340 (340) |

Time for the hardest weights (prime 1 / prime 2), and the process's peak memory:

| Space | Weight | Unknowns | Equations | Time (s) | Peak memory |
|---|---|---|---|---|---|
| First entry | 6 | 1,962 | 1,924 | 0.6 / 1.0 | 73 MB |
| First entry | 7 | 5,787 | 5,636 | 107 / 98 | 236 MB |
| Steinmann | 7 | 1,206 | 1,546 | 0.6 / 1.0 | 69 MB |
| Steinmann | 8 | 2,493 | 3,291 | 13.2 / 12.5 | 106 MB |
| Extended Steinmann | 7 | 882 | 1,312 | 0.4 / 0.7 | 66 MB |
| Extended Steinmann | 8 | 1,656 | 2,550 | 8.1 / 7.2 | 92 MB |

Where each run stopped, and why. All three stopped on time, never on memory (the largest peak was 236 MB, far under 4 GB):

- First entry: after weight 7. Weight 7 took about 100 s per prime, about 170 times weight 6; the same growth would make weight 8 take hours.
- Steinmann: after weight 8. Weight 9 was predicted at about 280 s for one prime, past the budget.
- Extended Steinmann: after weight 8. Weight 9 was predicted at about 160 s for one prime, so both primes would pass the 5-minute limit.

The prediction is simple: the last weight's time multiplied by its growth over the weight before. It may overestimate, but the rule was to stop, not to try.

## Where the time goes, and what to do next

A profile of the extended Steinmann build to weight 8 (`cProfile`) shows about 85% of the time in the forward elimination (`reduce_row` in `src/symbolspace/modp.py`), about 13% in the backward pass, and about 1% in writing out the equations. The time grows much faster than the number of unknowns because the matrices fill in: the stored basis has about 4 times more non-zero numbers at each weight (39,864 at extended Steinmann weight 8), so the equations get denser and elimination creates still more non-zeros.

What I would do next, in this order:

1. Hand the solving to the C++ solver (SparseRREF) as the plan says, once the Linux layer exists. The equation-building is cheap, so the handover is clean: write each weight's equations as a Matrix Market file, solve, read back the null space. This is the honest "after" measurement against the curve above.
2. Before or alongside that, one pure-Python change is worth trying, because it attacks the fill-in rather than the language: split the unknowns by last letter and solve the small blocks first, and keep the basis sparse (choose pivots that keep few non-zeros). If that alone moves weight 9 and 10 under a minute, it also makes better test matrices for the C++ solver.
3. A NumPy dense version is not worth it as a main path: the first-entry weight-8 matrix is about 17,000 by 17,000, which is near the memory limit as a dense table. It could still be useful as a second, independent solver for the small weights.

Open questions:

- The D-matrix discrepancy above. If it matters to anyone else, the right move is to check the n = 7 table the same way and then ask the authors; I have contacted nobody.
- I have not checked the Steinmann count at weights 9 to 12 or the extended Steinmann count at weights 9 to 13; those wait for the faster solver.

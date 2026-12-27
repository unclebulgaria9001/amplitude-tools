"""Exact linear algebra modulo a prime, written out plainly.

A sparse vector or matrix row is a Python dict {column index: value}, with
values kept in the range 1 .. p-1 (zero entries are simply left out).

The one routine that matters is `null_space`: given the rows of a matrix,
it returns the rank and a basis of all vectors x with (row . x) = 0 for
every row. It does ordinary Gaussian elimination:

1. Forward pass. Each new row is cleared of every column that already has
   a pivot row (smallest column first), then, if anything is left, its
   smallest column becomes a new pivot and the row is scaled so that the
   pivot entry is 1.
2. Backward pass. Pivot rows are visited from the largest pivot column to
   the smallest and cleared of all later pivot columns, giving the reduced
   row echelon form (RREF).
3. Every column without a pivot is a free column. Setting that free value
   to 1 and the other free values to 0 fixes the pivot values, which gives
   one null-space vector per free column.

Everything is deterministic: the same input rows in the same order give
the same output.
"""

from __future__ import annotations

import heapq


def is_probable_prime(n: int) -> bool:
    """Deterministic Miller-Rabin test, exact for n < 3.3e24."""
    if n < 2:
        return False
    small = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41)
    for q in small:
        if n % q == 0:
            return n == q
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in small:
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def reduce_row(row: dict, pivots: dict, p: int) -> dict:
    """Clear every pivot column from `row` (a new dict is returned).

    `pivots` maps a pivot column c to its row, which has entry 1 at c and
    only columns larger than c otherwise (echelon form). Clearing in
    increasing column order therefore never brings back a cleared column.
    """
    row = dict(row)
    heap = [c for c in row if c in pivots]
    heapq.heapify(heap)
    seen = set(heap)
    while heap:
        c = heapq.heappop(heap)
        v = row.get(c)
        if not v:
            continue
        prow = pivots[c]
        for cc, pv in prow.items():
            nv = (row.get(cc, 0) - v * pv) % p
            if nv:
                row[cc] = nv
                if cc not in seen and cc in pivots:
                    seen.add(cc)
                    heapq.heappush(heap, cc)
            else:
                row.pop(cc, None)
    return row


def echelon(rows, p: int) -> dict:
    """Forward pass. Returns {pivot column: pivot row} in echelon form."""
    pivots: dict[int, dict] = {}
    for r in rows:
        r = {c: v % p for c, v in r.items() if v % p}
        if not r:
            continue
        r = reduce_row(r, pivots, p)
        if not r:
            continue
        c0 = min(r)
        inv = pow(r[c0], p - 2, p)
        if inv != 1:
            r = {c: v * inv % p for c, v in r.items()}
        pivots[c0] = r
    return pivots


def rref(pivots: dict, p: int) -> dict:
    """Backward pass: make every pivot column zero in all other rows."""
    done: dict[int, dict] = {}
    for c in sorted(pivots, reverse=True):
        row = pivots[c]
        # Clear the later pivot columns; those rows are already fully reduced,
        # so one pass over the current row's own columns is enough.
        for cc in [k for k in row if k != c and k in done]:
            v = row.get(cc)
            if not v:
                continue
            for k, pv in done[cc].items():
                nv = (row.get(k, 0) - v * pv) % p
                if nv:
                    row[k] = nv
                else:
                    row.pop(k, None)
        done[c] = row
    return done


def rank(rows, p: int) -> int:
    return len(echelon(rows, p))


def null_space(rows, ncols: int, p: int):
    """Return (rank, basis) for the null space of the matrix with these rows.

    Each basis vector is a dict {column: value}. There is one vector per free
    column, in increasing order of the free column.
    """
    piv = rref(echelon(rows, p), p)
    free = [c for c in range(ncols) if c not in piv]
    # For each free column, which pivot rows mention it.
    mentions: dict[int, list] = {f: [] for f in free}
    for pc, row in piv.items():
        for c, v in row.items():
            if c != pc:
                mentions[c].append((pc, v))
    basis = []
    for f in free:
        vec = {f: 1}
        for pc, v in sorted(mentions[f]):
            vec[pc] = (-v) % p
        basis.append(vec)
    return len(piv), basis

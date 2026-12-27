"""Build a symbol space weight by weight (the "last-entry" method).

Plain description
-----------------
A weight-w symbol is stored by its last-entry decomposition: a list of
(weight-(w-1) basis element j, last letter beta, coefficient) entries. So a
weight-w basis element is a sparse vector over the index j*L + beta, where L
is the number of letters (9 for the hexagon).

To go from weight w-1 to weight w:

1. Unknowns: one coefficient x[j, beta] for every weight-(w-1) basis
   element j and every letter beta.
2. Expand one step further: element j of weight w-1 is itself
   sum_{k, alpha} M[j][k, alpha] f_k (x) alpha, with f_k the weight-(w-2)
   basis. So the candidate is
       sum_{j, beta} x[j, beta] sum_{k, alpha} M[j][k, alpha] f_k (x) alpha (x) beta,
   and its double coproduct F^{alpha, beta}, read off at each f_k, is
       sum_j M[j][k, alpha] x[j, beta].
3. Conditions on the last two entries: for every f_k and every condition
   row (integrability, and neighbour bans where asked for):
       sum_{alpha, beta} D[alpha, beta] sum_j M[j][k, alpha] x[j, beta] = 0.
4. Solve exactly modulo a prime. The null space is the weight-w basis; its
   size is the dimension we compare with the published table.

Weight 0 is the constant 1. Weight 1 keeps only the allowed first entries.

Spaces
------
- "first_entry": integrability only (plus the first-entry rule).
- "steinmann": also the neighbour bans, but only between entries 1 and 2
  (imposed when building weight 2; later weights inherit them because they
  only append letters on the right).
- "extended_steinmann": the neighbour bans between every pair of
  neighbouring entries (imposed at every weight from 2 on).
"""

from __future__ import annotations

from . import modp

SPACES = ("first_entry", "steinmann", "extended_steinmann")


def conditions_for(space: str, weight: int, integrability, bans):
    """Which double-coproduct condition rows apply when building `weight`."""
    if space == "first_entry":
        return list(integrability)
    if space == "steinmann":
        return list(integrability) + (list(bans) if weight == 2 else [])
    if space == "extended_steinmann":
        return list(integrability) + list(bans)
    raise ValueError(f"unknown space {space!r}")


def weight_one(nletters: int, first_entry: list[int]):
    """Weight-1 basis: one element per allowed first letter (over weight 0)."""
    return [{0 * nletters + b: 1} for b in sorted(first_entry)]


def next_weight(prev_basis, nletters: int, conditions, p: int):
    """Build weight w from the weight-(w-1) basis `prev_basis`.

    prev_basis[j] is a dict {k*nletters + alpha: coefficient} describing
    element j in terms of the weight-(w-2) basis. `conditions` is a list of
    dicts {(alpha, beta): coefficient}. Returns (basis, stats).
    """
    L = nletters
    # For each first letter alpha of a pair: the (row, beta, coefficient) list.
    by_alpha: dict[int, list] = {}
    for r, cond in enumerate(conditions):
        for (alpha, beta), c in cond.items():
            by_alpha.setdefault(alpha, []).append((r, beta, c % p))
    nrows_per_k = len(conditions)

    # Equation (k, r) has index k * nrows_per_k + r.
    eqs: dict[int, dict] = {}
    for j, elem in enumerate(prev_basis):
        for idx, m in elem.items():
            k, alpha = divmod(idx, L)
            for r, beta, c in by_alpha.get(alpha, ()):
                e = eqs.setdefault(k * nrows_per_k + r, {})
                col = j * L + beta
                v = (e.get(col, 0) + c * m) % p
                if v:
                    e[col] = v
                else:
                    e.pop(col, None)
    rows = [eqs[i] for i in sorted(eqs) if eqs[i]]
    ncols = len(prev_basis) * L
    rk, basis = modp.null_space(rows, ncols, p)
    stats = {
        "unknowns": ncols,
        "equations": len(rows),
        "equation_nonzeros": sum(len(r) for r in rows),
        "rank": rk,
        "dimension": len(basis),
        "basis_nonzeros": sum(len(b) for b in basis),
    }
    return basis, stats


def build(space: str, max_weight: int, p: int, integrability, bans,
          nletters: int, first_entry: list[int], on_weight=None):
    """Build weights 0..max_weight; return the list of dimensions.

    `on_weight(weight, basis, stats)` is called after each weight; if it
    returns False the build stops early.
    """
    dims = [1]
    if on_weight and on_weight(0, [{}], {"dimension": 1}) is False:
        return dims
    if max_weight < 1:
        return dims
    basis = weight_one(nletters, first_entry)
    dims.append(len(basis))
    if on_weight and on_weight(1, basis, {"dimension": len(basis), "unknowns": nletters,
                                          "equations": nletters - len(first_entry)}) is False:
        return dims
    for w in range(2, max_weight + 1):
        conds = conditions_for(space, w, integrability, bans)
        basis, stats = next_weight(basis, nletters, conds, p)
        dims.append(len(basis))
        if on_weight and on_weight(w, basis, stats) is False:
            break
    return dims

"""Read the hexagon condition matrices from the ancillary file Dmatrices.m.

The file comes with arXiv:2005.06735 and is not kept in git (no licence is
stated for it); docs/SETUP.md says how to fetch it.

What we read (n = 6, the hexagon):

- `coproducts6`: the order of the 81 double coproducts F[x, y], for x and y
  running over the nine letters a, b, c, mu, mv, mw, yu, yv, yw.
- `D6Integrability`: 26 rows of 81 whole numbers. Row i says
  sum over (x, y) of D[i][(x, y)] * F^{x, y} = 0 (the paper's eq. 24).
- `D6Steinmann`: 3 rows, the extended Steinmann conditions F^{a,b} = F^{b,c}
  = F^{c,a} = 0 (the paper's eq. 30).

The file is plain Mathematica text; we parse it with a small hand-written
reader, never by running it.
"""

from __future__ import annotations

import hashlib
import os
import re

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DEFAULT_PATH = os.path.join(REPO_ROOT, "data", "arxiv_2005.06735", "Dmatrices.m")
EXPECTED_SHA256 = "4de96c6414bad8944de436abab218de04119f1fb06d4e58c61e49335d793876b"

# Our fixed letter order. It matches the order used in the file.
LETTERS = ["a", "b", "c", "mu", "mv", "mw", "yu", "yv", "yw"]
FIRST_ENTRY_LETTERS = ["a", "b", "c"]


def _definition(text: str, name: str) -> str:
    """Return the right-hand side of `name = ...;` (up to the matching brace)."""
    m = re.search(r"^" + re.escape(name) + r"\s*=\s*", text, flags=re.M)
    if not m:
        raise ValueError(f"{name} not found in Dmatrices.m")
    i = m.end()
    if text[i] != "{":
        raise ValueError(f"{name} does not start with a list")
    depth = 0
    for j in range(i, len(text)):
        ch = text[j]
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth == 0:
                return text[i : j + 1]
    raise ValueError(f"unbalanced braces in {name}")


def _int_matrix(src: str) -> list[list[int]]:
    rows = re.findall(r"\{([^{}]*)\}", src[1:-1])
    out = []
    for r in rows:
        vals = [int(x) for x in re.sub(r"\s+", "", r).split(",") if x != ""]
        out.append(vals)
    return out


def file_sha256(path: str = DEFAULT_PATH) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def load_hexagon(path: str = DEFAULT_PATH, check_hash: bool = True):
    """Return (integrability, steinmann) as lists of sparse rows.

    Each row is a dict {(x, y): coefficient} with x, y letter indices into
    LETTERS, meaning sum coefficient * F^{x, y} = 0.
    """
    if not os.path.exists(path):
        raise FileNotFoundError(
            f"{path} is missing. Fetch it as described in docs/SETUP.md."
        )
    if check_hash and file_sha256(path) != EXPECTED_SHA256:
        raise ValueError("Dmatrices.m does not have the expected SHA-256; see docs/SETUP.md")
    with open(path, encoding="utf-8", errors="replace") as f:
        text = f.read()

    order_src = _definition(text, "coproducts6")
    pairs = re.findall(r"F\[\s*(\w+)\s*,\s*(\w+)\s*\]", order_src)
    if len(pairs) != 81:
        raise ValueError("expected 81 double coproducts for n=6")
    index = {name: i for i, name in enumerate(LETTERS)}
    pair_index = [(index[x], index[y]) for x, y in pairs]

    def rows_of(name):
        mat = _int_matrix(_definition(text, name))
        out = []
        for r in mat:
            if len(r) != 81:
                raise ValueError(f"{name}: row of length {len(r)}, expected 81")
            out.append({pair_index[k]: v for k, v in enumerate(r) if v})
        return out

    return rows_of("D6Integrability"), rows_of("D6Steinmann")

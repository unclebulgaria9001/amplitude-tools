# Setup

How to get this repository running from a fresh copy.

## 1. Python

Python 3.11 with SymPy (and NumPy, not used by the builder yet):

```
python -m pip install sympy numpy
```

pytest is optional; the tests also run with plain Python.

## 2. The D-matrix file (not in git)

The builder reads the hexagon condition table from the ancillary file `Dmatrices.m` attached to arXiv:2005.06735. arXiv states no licence of its own for this file, so it is not kept in this repository (it is listed in `.gitignore`). Fetch it into `data/arxiv_2005.06735/` from the repository root:

```
mkdir -p data/arxiv_2005.06735
curl -L -o data/arxiv_2005.06735/Dmatrices.m https://arxiv.org/src/2005.06735v1/anc/Dmatrices.m
```

Check it: it should be 4,258,385 bytes with SHA-256 `4de96c6414bad8944de436abab218de04119f1fb06d4e58c61e49335d793876b` (`sha256sum` on Linux or Git Bash; `Get-FileHash` in PowerShell). The reader refuses a file with a different hash.

What is used from it: the order of the 81 letter pairs (`coproducts6`) and the three neighbour bans (`D6Steinmann`). Its integrability table (`D6Integrability`) is read and tested, but the builder works out the integrability conditions from the letters instead; `docs/NOTES-first-builder.md` explains why.

## 3. Run

From the repository root:

```
python tests/run_known_answers.py      # or: python -m pytest tests
python src/run_hexagon.py --space all --max-weight 7
```

The second command writes a results file to `results/`.

## 4. Third-party code

Nothing from `third_party/` is used yet. The C++ solver (SparseRREF) and its build steps come in the next step of `docs/AMPLITUDES-SPEEDUP-TARGET.md`.

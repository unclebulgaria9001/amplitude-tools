# Sources and credit

Every outside source used in this repository is listed here with its link and licence. Add a row before using anything new.

| Source | Link | Licence | Used for |
|---|---|---|---|
| S. Caron-Huot, L. J. Dixon, J. M. Drummond, F. Dulat, J. Foster, Ö. Gürdoğan, M. von Hippel, A. J. McLeod, G. Papathanasiou, "The Steinmann Cluster Bootstrap for N=4 Super Yang-Mills Amplitudes", arXiv:2005.06735 (2020) | https://arxiv.org/abs/2005.06735 | arXiv non-exclusive distribution licence 1.0 (http://arxiv.org/licenses/nonexclusive-distrib/1.0/) | The nine hexagon letters (eq. 19), first-entry condition (eq. 22), integrability (eq. 24), Steinmann and extended Steinmann relations (eqs. 29, 30), and the pass marks: Table 1 |
| Ancillary file `Dmatrices.m` of arXiv:2005.06735 (v1); 4,258,385 bytes; SHA-256 `4de96c6414bad8944de436abab218de04119f1fb06d4e58c61e49335d793876b`; downloaded 2026-12-27 (UTC) | https://arxiv.org/src/2005.06735v1/anc/Dmatrices.m | No licence of its own is stated on the arXiv page or in the file. Not redistributed: kept out of git (`.gitignore`); fetch it as in `docs/SETUP.md` | The integrability matrix `D6Integrability` (26 conditions on 81 double coproducts) and `D6Steinmann` (3 neighbour conditions) |
| L. J. Dixon, Ö. Gürdoğan, A. J. McLeod, M. Wilhelm, "Bootstrapping a Stress-Tensor Form Factor through Eight Loops", arXiv:2204.11901 (2022), sections 2 and 3.1 | https://arxiv.org/abs/2204.11901 | arXiv non-exclusive distribution licence 1.0 | Reading only, for the next step (form-factor alphabet); not used in code yet |
| SymPy (Python algebra library) | https://www.sympy.org | BSD-3-Clause | Deriving the integrability conditions from the letters, as a cross-check of `Dmatrices.m` (only in the check script) |
| NumPy | https://numpy.org | BSD-3-Clause | Installed; not used by the builder yet |

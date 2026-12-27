# amplitude-tools

Open tools for one step of the "symbol bootstrap" used in scattering-amplitudes physics: building the list of allowed words (the function space), one letter longer each round, and checking it against published tables.

**State: early work. Nothing here is a result yet.**

## What this is for

Physicists write some collision answers as long words made from a small alphabet of letters. Only some words are allowed. Building the full list of allowed words is the slowest step of their pattern search, and the code they use for it is not public.

This project aims to make that step open, tested and fast.

## Rules of this repository

- Every number we report must first match a published table, number for number.
- Pass marks are written down before a run.
- Every count is computed on two different primes and must agree.
- Timings name the machine and are repeatable from a single command.
- The solver and builder are plain algorithms. No AI model is in the answer path.
- No claims beyond what the tests show.

## Layout

| Folder | What is in it |
|---|---|
| `src/` | The builder and helpers |
| `tests/` | Known-answer tests against published tables |
| `docs/` | Plans, notes and the scoping reports |
| `data/` | Small input files, each with its source and licence |
| `results/` | Timings and counts, with the command that made them |
| `third_party/` | Other people's open-source code, each under its own licence (not committed; see `docs/SETUP.md`) |

## Run it

See `docs/SETUP.md` first (one data file has to be fetched). Then, from the repository root:

- `python tests/run_known_answers.py` (or `python -m pytest tests`): the quick known-answer tests, a few seconds.
- `python src/run_hexagon.py --space extended_steinmann --max-weight 8`: a timed run that writes a results file to `results/`.

What the first builder does and does not reproduce is in `docs/NOTES-first-builder.md`. Plain meanings of the terms are in `docs/GLOSSARY.md`.

## Sources and credit

Every outside paper, data file and program used is listed in `SOURCES.md` with its link and licence.

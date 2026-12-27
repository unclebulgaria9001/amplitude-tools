# Hexagon symbol spaces: run of 2026-12-27T01:22:55Z

- Command: `python src/run_hexagon.py --space first_entry --max-weight 8 --budget-seconds 300`
- Machine: AMD Ryzen 9 270 w/ Radeon 780M Graphics, 16 logical processors, 15.3 GB memory; Windows 10 (10.0.26300); Python 3.11.9 (CPython)
- Other load: another long job was running on this laptop at the same time, so times are a little pessimistic.
- Integrability conditions: derived
- Pass marks: arXiv:2005.06735, Table 1 (symbol level), rows 'First entry', 'Steinmann', 'Ext. Stein.'
- Primes: 2147483647, 1073741827
- Total time: 207.46 s; peak memory of the process: 235.8 MB
- Every count matches the published number on both primes: yes

## first entry

| Weight | Count, prime 1 | Count, prime 2 | Published | Match | Time, prime 1 (s) | Time, prime 2 (s) | Peak memory so far, prime 1 (MB) | Unknowns | Equations |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 1 | 1 | 1 | yes | 0.0 | 0.0 | 59.4 | - | - |
| 1 | 3 | 3 | 3 | yes | 0.003 | 0.0 | 59.4 | 9 | 6 |
| 2 | 9 | 9 | 9 | yes | 0.0 | 0.0 | 59.4 | 27 | 18 |
| 3 | 26 | 26 | 26 | yes | 0.0 | 0.001 | 59.4 | 81 | 75 |
| 4 | 75 | 75 | 75 | yes | 0.002 | 0.003 | 59.4 | 234 | 220 |
| 5 | 218 | 218 | 218 | yes | 0.018 | 0.031 | 60.4 | 675 | 656 |
| 6 | 643 | 643 | 643 | yes | 0.599 | 0.966 | 73.1 | 1962 | 1924 |
| 7 | 1929 | 1929 | 1929 | yes | 106.712 | 97.699 | 235.6 | 5787 | 5636 |

- Prime 2147483647: stopped because: time budget: weight 8 predicted to take about 19026 s, past the budget; working out the conditions took 1.053 s
- Prime 1073741827: stopped because: reached --max-weight 7; working out the conditions took 0.273 s

Peak memory is the whole process's peak so far (it never goes down), read after each weight of the prime-1 build. It includes Python itself and everything built earlier in the same run, so run one space at a time for a clean figure.

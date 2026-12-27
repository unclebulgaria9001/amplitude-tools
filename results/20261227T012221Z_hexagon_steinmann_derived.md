# Hexagon symbol spaces: run of 2026-12-27T01:22:21Z

- Command: `python src/run_hexagon.py --space steinmann --max-weight 12 --budget-seconds 300`
- Machine: AMD Ryzen 9 270 w/ Radeon 780M Graphics, 16 logical processors, 15.3 GB memory; Windows 10 (10.0.26300); Python 3.11.9 (CPython)
- Other load: another long job was running on this laptop at the same time, so times are a little pessimistic.
- Integrability conditions: derived
- Pass marks: arXiv:2005.06735, Table 1 (symbol level), rows 'First entry', 'Steinmann', 'Ext. Stein.'
- Primes: 2147483647, 1073741827
- Total time: 28.89 s; peak memory of the process: 105.7 MB
- Every count matches the published number on both primes: yes

## steinmann

| Weight | Count, prime 1 | Count, prime 2 | Published | Match | Time, prime 1 (s) | Time, prime 2 (s) | Peak memory so far, prime 1 (MB) | Unknowns | Equations |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 1 | 1 | 1 | yes | 0.0 | 0.0 | 59.6 | - | - |
| 1 | 3 | 3 | 3 | yes | 0.004 | 0.0 | 59.6 | 9 | 6 |
| 2 | 6 | 6 | 6 | yes | 0.001 | 0.0 | 59.6 | 27 | 21 |
| 3 | 13 | 13 | 13 | yes | 0.0 | 0.0 | 59.6 | 54 | 63 |
| 4 | 29 | 29 | 29 | yes | 0.001 | 0.001 | 59.6 | 117 | 136 |
| 5 | 63 | 63 | 63 | yes | 0.004 | 0.006 | 59.6 | 261 | 309 |
| 6 | 134 | 134 | 134 | yes | 0.045 | 0.064 | 60.8 | 567 | 702 |
| 7 | 277 | 277 | 277 | yes | 0.627 | 1.017 | 68.9 | 1206 | 1546 |
| 8 | 562 | 562 | 562 | yes | 13.223 | 12.535 | 105.7 | 2493 | 3291 |

- Prime 2147483647: stopped because: time budget: weight 9 predicted to take about 279 s, past the budget; working out the conditions took 1.078 s
- Prime 1073741827: stopped because: reached --max-weight 8; working out the conditions took 0.211 s

Peak memory is the whole process's peak so far (it never goes down), read after each weight of the prime-1 build. It includes Python itself and everything built earlier in the same run, so run one space at a time for a clean figure.

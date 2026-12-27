# Hexagon symbol spaces: run of 2026-12-27T01:21:53Z

- Command: `python src/run_hexagon.py --space extended_steinmann --max-weight 13 --budget-seconds 300`
- Machine: AMD Ryzen 9 270 w/ Radeon 780M Graphics, 16 logical processors, 15.3 GB memory; Windows 10 (10.0.26300); Python 3.11.9 (CPython)
- Other load: another long job was running on this laptop at the same time, so times are a little pessimistic.
- Integrability conditions: derived
- Pass marks: arXiv:2005.06735, Table 1 (symbol level), rows 'First entry', 'Steinmann', 'Ext. Stein.'
- Primes: 2147483647, 1073741827
- Total time: 18.78 s; peak memory of the process: 91.5 MB
- Every count matches the published number on both primes: yes

## extended steinmann

| Weight | Count, prime 1 | Count, prime 2 | Published | Match | Time, prime 1 (s) | Time, prime 2 (s) | Peak memory so far, prime 1 (MB) | Unknowns | Equations |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 1 | 1 | 1 | yes | 0.0 | 0.0 | 59.5 | - | - |
| 1 | 3 | 3 | 3 | yes | 0.003 | 0.001 | 59.5 | 9 | 6 |
| 2 | 6 | 6 | 6 | yes | 0.0 | 0.001 | 59.5 | 27 | 21 |
| 3 | 13 | 13 | 13 | yes | 0.0 | 0.001 | 59.5 | 54 | 66 |
| 4 | 26 | 26 | 26 | yes | 0.001 | 0.002 | 59.5 | 117 | 145 |
| 5 | 51 | 51 | 51 | yes | 0.003 | 0.03 | 59.5 | 234 | 312 |
| 6 | 98 | 98 | 98 | yes | 0.037 | 0.073 | 60.5 | 459 | 647 |
| 7 | 184 | 184 | 184 | yes | 0.426 | 0.626 | 66.7 | 882 | 1312 |
| 8 | 340 | 340 | 340 | yes | 8.143 | 7.991 | 91.4 | 1656 | 2550 |

- Prime 2147483647: stopped because: time budget: weight 9 predicted to take about 156 s, past the budget; working out the conditions took 1.088 s
- Prime 1073741827: stopped because: reached --max-weight 8; working out the conditions took 0.236 s

Peak memory is the whole process's peak so far (it never goes down), read after each weight of the prime-1 build. It includes Python itself and everything built earlier in the same run, so run one space at a time for a clean figure.

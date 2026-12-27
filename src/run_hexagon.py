"""Build the hexagon symbol spaces weight by weight, time them, record results.

Usage (from the repository root):

    python src/run_hexagon.py --space extended_steinmann --max-weight 8
    python src/run_hexagon.py --space all --max-weight 7

Each count is computed on both primes in tests/pass_marks.py and compared
with the published number (arXiv:2005.06735, Table 1). A results file is
written to results/ with the machine, the command, and the time and peak
memory per weight.

Limits: the run stops before a weight whose predicted time would take the
run past --budget-seconds, or after a weight where peak memory passed
--max-memory-gb. Where it stopped, and why, is written to the results file.

--conditions chooses where the integrability conditions come from:
"derived" (default; worked out from the letters of the paper, see
src/symbolspace/derive_hexagon.py) or "file" (the D6Integrability matrix of
Dmatrices.m; see docs/NOTES-first-builder.md for why this is not the
default).
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(ROOT, "tests"))

from symbolspace import builder, machine  # noqa: E402
from symbolspace.dmatrices import FIRST_ENTRY_LETTERS, LETTERS, load_hexagon  # noqa: E402
from pass_marks import PASS_MARKS, PRIMES, SOURCE  # noqa: E402


def get_conditions(source: str, p: int):
    integ_file, bans = load_hexagon()
    if source == "file":
        return integ_file, bans
    from symbolspace.derive_hexagon import integrability_rows

    return integrability_rows(p), bans


def run_one(space, p, max_weight, conditions, deadline, max_mem):
    integ, bans = conditions
    rows = []
    t_last = [time.perf_counter()]
    durations = []
    stop = {"reason": f"reached --max-weight {max_weight}"}

    def on_weight(w, basis, stats):
        now = time.perf_counter()
        dtw = now - t_last[0]
        t_last[0] = now
        durations.append(dtw)
        mem = machine.peak_memory_bytes()
        rows.append({"weight": w, "dimension": stats["dimension"], "seconds": round(dtw, 3),
                     "peak_memory_mb": round(mem / 2**20, 1),
                     "unknowns": stats.get("unknowns"), "equations": stats.get("equations"),
                     "equation_nonzeros": stats.get("equation_nonzeros"),
                     "basis_nonzeros": stats.get("basis_nonzeros")})
        print(f"  p={p} weight {w}: dimension {stats['dimension']}  "
              f"{dtw:.2f} s  peak {mem / 2**20:.0f} MB", flush=True)
        if mem > max_mem:
            stop["reason"] = f"peak memory {mem / 2**30:.2f} GB passed the limit after weight {w}"
            return False
        if w >= max_weight:
            return True
        # Predict the next weight from the growth of the last two.
        if len(durations) >= 2 and durations[-2] > 0.05:
            ratio = max(durations[-1] / durations[-2], 1.0)
        else:
            ratio = 10.0
        predicted = durations[-1] * ratio
        if now + predicted > deadline:
            stop["reason"] = (f"time budget: weight {w + 1} predicted to take about "
                              f"{predicted:.0f} s, past the budget")
            return False
        return True

    builder.build(space, max_weight, p, integ, bans, len(LETTERS),
                  [LETTERS.index(x) for x in FIRST_ENTRY_LETTERS], on_weight=on_weight)
    return rows, stop["reason"]


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--space", default="all", choices=list(builder.SPACES) + ["all"])
    ap.add_argument("--max-weight", type=int, default=7)
    ap.add_argument("--budget-seconds", type=float, default=280.0,
                    help="whole run, all spaces and both primes (default 280)")
    ap.add_argument("--max-memory-gb", type=float, default=4.0)
    ap.add_argument("--conditions", default="derived", choices=["derived", "file"])
    ap.add_argument("--no-write", action="store_true", help="do not write a results file")
    args = ap.parse_args(argv)

    spaces = list(builder.SPACES) if args.space == "all" else [args.space]
    start_wall = dt.datetime.now(dt.timezone.utc)
    t0 = time.perf_counter()
    deadline_all = t0 + args.budget_seconds
    max_mem = args.max_memory_gb * 2**30

    report = {"command": "python src/run_hexagon.py " + " ".join(argv if argv is not None else sys.argv[1:]),
              "started_utc": start_wall.strftime("%Y-%m-%dT%H:%M:%SZ"),
              "machine": machine.describe(), "pass_mark_source": SOURCE,
              "conditions": args.conditions, "primes": list(PRIMES), "spaces": {}}

    n_jobs = len(spaces) * len(PRIMES)
    job = 0
    all_ok = True
    for space in spaces:
        per_prime = {}
        reached = args.max_weight
        for p in PRIMES:
            # Share what is left of the budget fairly between the remaining jobs.
            now = time.perf_counter()
            deadline = now + (deadline_all - now) / (n_jobs - job)
            job += 1
            print(f"{space}, prime {p}:", flush=True)
            t_cond = time.perf_counter()
            conds = get_conditions(args.conditions, p)
            cond_seconds = time.perf_counter() - t_cond
            rows, reason = run_one(space, p, reached, conds, deadline, max_mem)
            reached = min(reached, rows[-1]["weight"])
            per_prime[str(p)] = {"rows": rows, "stopped": reason,
                                 "conditions_seconds": round(cond_seconds, 3)}
        # Compare both primes and the pass marks, weight by weight.
        marks = PASS_MARKS[space]
        table = []
        for w in range(reached + 1):
            dims = [per_prime[str(p)]["rows"][w]["dimension"] for p in PRIMES]
            pub = marks.get(w)
            agree = len(set(dims)) == 1
            match = (pub is not None and agree and dims[0] == pub)
            if pub is not None and not match:
                all_ok = False
            if not agree:
                all_ok = False
            table.append({"weight": w, "dims": dims, "published": pub,
                          "primes_agree": agree, "matches_published": match})
        report["spaces"][space] = {"per_prime": per_prime, "comparison": table, "weight_reached": reached}

    report["total_seconds"] = round(time.perf_counter() - t0, 2)
    report["final_peak_memory_mb"] = round(machine.peak_memory_bytes() / 2**20, 1)
    report["all_pass"] = all_ok

    print()
    for space, s in report["spaces"].items():
        print(space)
        for r in s["comparison"]:
            print(f"  weight {r['weight']:2d}: {r['dims']} published {r['published']}  "
                  f"{'MATCH' if r['matches_published'] else 'NO MATCH'}")
    print("all pass:", all_ok, f"({report['total_seconds']} s)")

    if not args.no_write:
        os.makedirs(os.path.join(ROOT, "results"), exist_ok=True)
        stamp = start_wall.strftime("%Y%m%dT%H%M%SZ")
        name = f"{stamp}_hexagon_{args.space}_{args.conditions}"
        with open(os.path.join(ROOT, "results", name + ".json"), "w", encoding="utf-8") as f:
            json.dump(report, f, indent=1)
        with open(os.path.join(ROOT, "results", name + ".md"), "w", encoding="utf-8") as f:
            f.write(render_markdown(report))
        print("wrote results/" + name + ".md and .json")
    return 0 if all_ok else 1


def render_markdown(r) -> str:
    m = r["machine"]
    out = [f"# Hexagon symbol spaces: run of {r['started_utc']}", "",
           f"- Command: `{r['command']}`",
           f"- Machine: {m['cpu']}, {m['logical_cpus']} logical processors, {m['ram_gb']} GB memory; "
           f"{m['os']}; Python {m['python']} ({m['implementation']})",
           "- Other load: another long job was running on this laptop at the same time, "
           "so times are a little pessimistic.",
           f"- Integrability conditions: {r['conditions']}",
           f"- Pass marks: {r['pass_mark_source']}",
           f"- Primes: {', '.join(str(p) for p in r['primes'])}",
           f"- Total time: {r['total_seconds']} s; peak memory of the process: {r['final_peak_memory_mb']} MB",
           f"- Every count matches the published number on both primes: {'yes' if r['all_pass'] else 'no'}",
           ""]
    for space, s in r["spaces"].items():
        out += [f"## {space.replace('_', ' ')}", "",
                "| Weight | Count, prime 1 | Count, prime 2 | Published | Match | "
                "Time, prime 1 (s) | Time, prime 2 (s) | Peak memory so far, prime 1 (MB) | Unknowns | Equations |",
                "|---|---|---|---|---|---|---|---|---|---|"]
        p1, p2 = [s["per_prime"][str(p)]["rows"] for p in r["primes"]]
        for c in s["comparison"]:
            w = c["weight"]
            out.append(f"| {w} | {c['dims'][0]} | {c['dims'][1]} | "
                       f"{c['published'] if c['published'] is not None else '? (not published)'} | "
                       f"{'yes' if c['matches_published'] else ('no' if c['published'] is not None else '-')} | "
                       f"{p1[w]['seconds']} | {p2[w]['seconds']} | {p1[w]['peak_memory_mb']} | "
                       f"{p1[w]['unknowns'] if p1[w]['unknowns'] is not None else '-'} | "
                       f"{p1[w]['equations'] if p1[w]['equations'] is not None else '-'} |")
        out.append("")
        for p in r["primes"]:
            pp = s["per_prime"][str(p)]
            out.append(f"- Prime {p}: stopped because: {pp['stopped']}; "
                       f"working out the conditions took {pp['conditions_seconds']} s")
        out.append("")
    out.append("Peak memory is the whole process's peak so far (it never goes down), read after "
               "each weight of the prime-1 build. It includes Python itself and everything built "
               "earlier in the same run, so run one space at a time for a clean figure.")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    sys.exit(main())

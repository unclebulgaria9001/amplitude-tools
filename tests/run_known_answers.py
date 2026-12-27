"""Run every test in tests/test_hexagon.py without needing pytest.

    python tests/run_known_answers.py

Prints one line per test and exits with code 1 if any fails.
"""

import os
import sys
import time
import traceback

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import test_hexagon  # noqa: E402


def main():
    failed = 0
    for name in sorted(n for n in dir(test_hexagon) if n.startswith("test_")):
        t = time.perf_counter()
        try:
            getattr(test_hexagon, name)()
            print(f"pass  {name}  ({time.perf_counter() - t:.1f} s)")
        except Exception:  # noqa: BLE001
            failed += 1
            print(f"FAIL  {name}")
            traceback.print_exc()
    print("all passed" if not failed else f"{failed} failed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())

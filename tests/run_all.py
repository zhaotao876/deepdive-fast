"""Run the verification scripts of this fork and report a single summary.

Each script under ``tests/`` is standalone and exits with a non-zero status
when a check fails, so they are simply run in sequence and their exit codes
are collected here.

Usage
-----
    python tests/run_all.py            # the quick verification suite
    python tests/run_all.py --all      # also the slow benchmark-style scripts
    python tests/run_all.py NAME ...   # only the given scripts (e.g. verify_xoshiro.py)
"""
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))

# the scripts that are quick enough to run on every change
QUICK = [
    "verify_xoshiro.py",
    "verify_config_options.py",
    "verify_memory_optimizations.py",
    "verify_step0.py",
    "verify_step0_e2e.py",
    "verify_numba_modules.py",
]

# slower scripts: statistical equivalence over many replicates / benchmarks
SLOW = [
    "verify_numba_fast.py",
    "bench_final.py",
]


def run(script):
    path = os.path.join(HERE, script)
    if not os.path.exists(path):
        print("MISSING: %s" % path)
        return False, 0.0
    print("=" * 88)
    print("running %s" % script)
    print("=" * 88)
    sys.stdout.flush()
    t0 = time.time()
    rc = subprocess.run([sys.executable, path]).returncode
    dt = time.time() - t0
    print("\n-> %s  (%s, %.1f s)\n"
          % ("OK" if rc == 0 else "FAILED (exit %d)" % rc, script, dt))
    return rc == 0, dt


def main(argv):
    if "--help" in argv or "-h" in argv:
        print(__doc__)
        return 0
    if "--all" in argv:
        scripts = QUICK + SLOW
    elif argv:
        scripts = argv
    else:
        scripts = QUICK

    results = {}
    for script in scripts:
        ok, dt = run(script)
        results[script] = (ok, dt)

    print("=" * 88)
    print("summary")
    print("=" * 88)
    for script, (ok, dt) in results.items():
        print("  %-32s %-6s %6.1f s" % (script, "OK" if ok else "FAILED", dt))

    failed = [s for s, (ok, _) in results.items() if not ok]
    print()
    if failed:
        print("FAILED: %d of %d script(s): %s"
              % (len(failed), len(results), ", ".join(failed)))
        return 1
    print("all %d script(s) passed" % len(results))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))

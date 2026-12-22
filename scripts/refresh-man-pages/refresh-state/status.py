#!/usr/bin/env python3
"""Print the man-page bulk refresh status from the per-batch state files.

Usage: python3 scripts/refresh-man-pages/refresh-state/status.py

Each bulk PR commits one bulk-NNN.state file whose first line is a
header comment recording the batch. This script aggregates them so the
refresh can be resumed after any pause:

    cat scripts/refresh-man-pages/refresh-state/bulk-*.state > /tmp/man-refresh.state
    python3 scripts/refresh-man-pages/refresh_all.py run \
      --max-lines 500 --state-file /tmp/man-refresh.state --resume --json
"""
import glob
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))

def main():
    files = sorted(glob.glob(os.path.join(HERE, "bulk-*.state")))
    if not files:
        print("no bulk-*.state files found")
        return
    total = 0
    print(f"{'file':<18} {'specs':>6}  header")
    print("-" * 70)
    for path in files:
        lines = [l.strip() for l in open(path, encoding="utf-8")
                 if l.strip() and not l.startswith("#")]
        header = ""
        with open(path, encoding="utf-8") as f:
            for line in f:
                if line.startswith("#"):
                    header = line[1:].strip()
                    break
        total += len(lines)
        print(f"{os.path.basename(path):<18} {len(lines):>6}  {header}")
    print("-" * 70)
    print(f"{'total':<18} {total:>6} completed specs")
    print("resume: cat bulk-*.state > /tmp/man-refresh.state && "
          "refresh_all.py run --max-lines 500 --state-file /tmp/man-refresh.state --resume")

if __name__ == "__main__":
    sys.exit(main())

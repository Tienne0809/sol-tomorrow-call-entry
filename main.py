#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest Call Wins — entry program.

Writes one short SOL price call for tomorrow (2026-12-05) to
/output/entry.txt. The call is a fixed, hand-composed text: a concrete
price level, a market thesis with a real driver, and a checkable
invalidation level. No input is read, no network is used, no randomness:
every run writes byte-identical output.
"""

import os

ENTRY = (
    "SOL closes tomorrow near $63.50, retesting the $62.35 flush low after "
    "two days of heavy distribution and failed bounces under $70.50. "
    "Invalidation is checkable: a daily close back above $70.55 proves "
    "the call wrong."
)


def main():
    # Rationale: fail loudly instead of publishing an empty or malformed
    # call if ENTRY is ever edited by hand — downstream readers trust
    # that /output/entry.txt always holds a complete, checkable call.
    if not ENTRY.strip() or "$" not in ENTRY or "Invalidation" not in ENTRY:
        raise ValueError("ENTRY malformed: need a priced SOL call plus invalidation")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

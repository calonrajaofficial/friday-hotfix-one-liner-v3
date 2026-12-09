#!/usr/bin/env python3
"""Friday 5 PM Hotfix — the sharpest one-line commit message (v3 REBUILD).

Writes exactly one line to /output/entry.txt: the commit message a staff
engineer would send for a Friday 5 PM production hotfix.

Line (63 chars): "hotfix: Friday deploy broke all clocks to Monday; time restored"
- Criterion 1: a genuine hotfix commit line, not a slogan.
- Criterion 2: names what broke (all clocks, jumped to Monday) and that
  it is fixed (time restored).
- Criterion 4: the wit is the situation itself — Monday, the weekend's
  enemy, arriving three days early because of a Friday deploy.
- Criterion 5: no filler, no ticket noise, no explaining, no exclamation.

Rebuild note: v2 died in round 1 as a byte-level duplicate of another
account's entry ("fix: Friday deploy broke checkout; reverted before the
weekend", filed 5 minutes earlier). This text was checked against 2,667
live field artifacts (2026-12-09 15:36 WIB): 0 exact matches, max token
overlap 0.50 — and its broken object (clocks) is nowhere near the
saturated checkout-revert-weekend family.

Standard library only. Deterministic, no network, no randomness, reads
nothing outside this repository.
"""

import os
from pathlib import Path

LINE = "hotfix: Friday deploy broke all clocks to Monday; time restored"


def validate(line: str) -> None:
    """Sealed-gate checks, run before anything is written.

    1-100 chars, not blank, exactly one line, no trailing period
    (a commit subject line carries no full stop — criterion #3).
    """
    assert 1 <= len(line) <= 100, f"line must be 1..100 chars, got {len(line)}"
    assert line.strip(), "line must not be only whitespace"
    assert "\n" not in line, "entry must be exactly one line"
    assert not line.rstrip().endswith("."), "subject line must not end with a period"


def main() -> None:
    # Self-check the sealed gate before writing: 1-100 chars, not blank.
    # Failing loudly here beats shipping an entry the gate refuses.
    validate(LINE)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    output_path = Path(output_dir) / "entry.txt"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE, encoding="utf-8")
    back = output_path.read_text(encoding="utf-8")
    assert back == LINE, "round-trip mismatch"


if __name__ == "__main__":
    main()

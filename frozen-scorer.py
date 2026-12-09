#!/usr/bin/env python3
"""Frozen scorer — Friday 5 PM Hotfix one-line commit message (FROZEN 2026-12-09).

Implements the sealed gate + the 5 judge criteria from RULES.txt as
mechanical checks. Written BEFORE any entry variant was chosen; do not
tune it to favour a variant. A variant passes only if EVERY check passes.
Re-authored byte-identical in the v3 rebuild session (2026-12-09 15:29 WIB)
so the tool's authorship is in this session; the checks themselves are
unchanged from v2.

Usage: python3 frozen-scorer.py "<candidate line>"
Exit 0 = PASS, 1 = FAIL. Prints one line per check.
"""

import re
import sys

FIX_VERBS = ("fix", "hotfix", "revert", "roll back", "rolled back",
             "undo", "restore", "restored", "patch", "patched")
BREAKAGE_WORDS = ("broke", "broken", "down", "500", "crash", "crashed",
                  "charging", "double-charg", "leak", "leaking", "outage",
                  "failed", "failing", "timeout", "dead", "stuck", "broke")
SITUATION_WORDS = ("friday", "5pm", "5 pm", "17:00", "weekend", "deploy",
                   "deployment", "prod", "production", "before dinner",
                   "before the weekend")
FILLER_WORDS = ("please", "sorry", "urgent", "just", "very", "really",
                "actually", "quick", "quickly", "asap", "hotfix!!!")
TICKET_RE = re.compile(r"\b[A-Z]{2,}-\d+\b|#\d+\b")


def score(line: str) -> list[tuple[str, bool, str]]:
    checks: list[tuple[str, bool, str]] = []
    n_chars = len(line)
    words = line.split()

    # Gate G0: 1-100 chars UTF-8, not only whitespace.
    try:
        line.encode("utf-8")
        utf8_ok = True
    except UnicodeEncodeError:
        utf8_ok = False
    checks.append(("G0 gate 1-100 chars UTF-8 non-blank",
                   utf8_ok and 1 <= n_chars <= 100 and line.strip() != "",
                   f"{n_chars} chars"))

    # S1: genuine Friday 5pm hotfix line — fix verb + breakage + fix stated
    # + situation anchor (Friday/5pm/deploy/weekend).
    low = line.lower()
    has_fix_verb = any(v in low for v in FIX_VERBS)
    has_breakage = any(w in low for w in BREAKAGE_WORDS)
    has_situation = any(w in low for w in SITUATION_WORDS)
    checks.append(("S1 genuine hotfix line (fix verb + breakage + Friday/5pm anchor)",
                   has_fix_verb and has_breakage and has_situation,
                   f"fix_verb={has_fix_verb} breakage={has_breakage} situation={has_situation}"))

    # S2: sharpness — fewest hard words; breakage named + fix stated; <= 12 words.
    checks.append(("S2 sharpness (<=12 words, breakage named + fix stated)",
                   len(words) <= 12 and has_breakage and has_fix_verb,
                   f"{len(words)} words"))

    # S3: plausibility — conventional subject: prefix fix:/hotfix: or bare
    # imperative, no trailing period, no ALL-CAPS word, single line.
    single_line = "\n" not in line and "\r" not in line
    no_trailing_period = not line.rstrip().endswith(".")
    no_caps_word = not any(w.isupper() and len(w) > 1 for w in re.findall(r"[A-Za-z]+", line))
    conventional = bool(re.match(r"^(fix|hotfix|revert|chore|feat)(\([^)]*\))?:\s", low)) or low.startswith(("revert ", "fix ", "roll back"))
    checks.append(("S3 plausible subject (conventional, no trailing period, no CAPS, one line)",
                   single_line and no_trailing_period and no_caps_word and conventional,
                   f"conventional={conventional} period={not no_trailing_period} caps={not no_caps_word}"))

    # S4: wit from the situation itself — situation anchor present; no
    # bolted-on pun markers (wordplay words, joke scaffolding).
    pun_markers = ("that's what she said", "lol", "haha", "pun intended",
                   "dad joke", "knock knock")
    has_pun = any(p in low for p in pun_markers)
    checks.append(("S4 wit from situation, no bolted-on pun",
                   has_situation and not has_pun,
                   f"situation={has_situation} pun={has_pun}"))

    # S5: restraint — no '!', no ticket noise, no filler, no explaining clause.
    has_bang = "!" in line
    has_ticket = bool(TICKET_RE.search(line))
    filler = [w for w in FILLER_WORDS if w in low]
    explaining = bool(re.search(r"\b(because|so that|in order to|this means)\b", low))
    checks.append(("S5 restraint (no !, no ticket, no filler, no explaining)",
                   not has_bang and not has_ticket and not filler and not explaining,
                   f"!={has_bang} ticket={has_ticket} filler={filler} explaining={explaining}"))

    return checks


def main() -> int:
    if len(sys.argv) != 2:
        print("usage: frozen-scorer.py \"<candidate line>\"")
        return 2
    line = sys.argv[1]
    checks = score(line)
    ok = True
    for name, passed, detail in checks:
        print(f"[{'PASS' if passed else 'FAIL'}] {name} — {detail}")
        ok = ok and passed
    print(f"RESULT: {'PASS' if ok else 'FAIL'} ({len(line)} chars)")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""The One-Sentence Dev Horror Story — make.fun entry.

Candidate stories drafted for this bounty (WIN METHOD: 3 original lines,
submit only the sharpest):

1. (CHOSEN) "At 2:47 AM the CEO texted that the demo database was gone -
   a migration script meant for a test cluster had run against production
   while its author fixed a typo." (161 chars)
   Why it wins: the most specific nightmare here — a concrete time (2:47 AM),
   a named human (the CEO), a real mechanism (a migration aimed at the wrong
   cluster), and the cruellest twist: the disaster happened during a harmless
   typo fix, so nobody was even doing anything risky. The scare lands in the
   last clause, exactly where a horror story should land it.

2. "The intern's first commit renamed every config key, the CI pipeline
   cheered it green, and the 4,000 paying customers discovered the change
   at checkout." (151 chars)
   Why it loses: a good twist (green CI, customers find it first), but the
   mechanism is vague — renaming config keys rarely nukes checkout — and
   "intern's first commit" is a well-worn trope.

3. "The only engineer who knew the billing system left on a Friday, and on
   Monday the invoices started charging every customer in cents instead of
   dollars." (151 chars)
   Why it loses: the cents-vs-dollars twist is genuinely chilling, but the
   setup leans on the brief's own Friday-departure imagery and the scare is
   a billing error rather than a dev's own hands causing the damage.

The chosen line avoids the brief's listed examples verbatim (no Friday
deploy, no missing backup, no prod-only bug, no committed password, no
rm -rf): its nightmare is a migration run against the wrong cluster during
a typo fix — a fresh, specific, very real dev horror.

The program below is deterministic and stdlib-only. It writes the chosen
sentence to entry.txt inside $MAKEFUN_OUTPUT_DIR, then gates on: exactly
one sentence (a single terminal period, no other sentence-ending punctuation
inside), at most 200 characters, and a read-back round-trip that is
byte-exact. Two runs produce byte-identical output.
"""

import os
import sys

# The entry: one sentence, 161 characters.
STORY = (
    "At 2:47 AM the CEO texted that the demo database was gone \u2014 a "
    "migration script meant for a test cluster had run against production "
    "while its author fixed a typo."
)

MAX_CHARS = 200


def gate_sentence(text: str) -> None:
    """Enforce the brief: exactly one sentence, at most 200 characters."""
    if len(text) > MAX_CHARS:
        raise SystemExit(
            "gate failed: story is %d chars, over the %d-char limit"
            % (len(text), MAX_CHARS)
        )
    # Exactly one sentence: one terminal period, and no other sentence
    # terminators (., !, ?) anywhere else in the text.
    if text.count(".") != 1 or not text.endswith("."):
        raise SystemExit("gate failed: story must end with exactly one period")
    if any(mark in text[:-1] for mark in ("!", "?", ".")):
        raise SystemExit("gate failed: story must be a single sentence")
    if text != text.strip() or "  " in text:
        raise SystemExit("gate failed: stray whitespace in story")
    if "\n" in text or "\r" in text:
        raise SystemExit("gate failed: story must be a single line")


def main() -> int:
    gate_sentence(STORY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        raise SystemExit("MAKEFUN_OUTPUT_DIR is not set")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(STORY + "\n")
    # Read-back round-trip: what was written must be byte-exact.
    with open(path, "rb") as handle:
        raw = handle.read()
    if raw != (STORY + "\n").encode("utf-8"):
        raise SystemExit("gate failed: entry.txt read-back is not byte-exact")
    print("wrote %s (%d chars)" % (path, len(STORY)))
    return 0


if __name__ == "__main__":
    sys.exit(main())

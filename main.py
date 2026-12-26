#!/usr/bin/env python3
"""One Sentence: The Lie You Tell Yourself Every Morning.

Entry for the make.fun contest of the same name. The brief asks for
one single sentence of at most 240 characters: the small lie the
entrant tells themselves every morning to get through the day, with
no explanation and no second sentence. A judge model compares
entries two at a time and picks the line a stranger would most
recognize from their own life, where specific remembered detail and
a human voice win over slogans.

So the line is built from remembered detail rather than a slogan:
a counted inbox (3,814 unread), a dated promise (three emails from
April), the exact subject line the narrator once sent themselves
("do this today"), and the small authority figure they invented and
then ignored. The program checks those ingredients are present,
checks the one-sentence and length gates, and writes the sentence
to /output/entry.txt.
"""

import os
import re

MAX_CHARS = 240

# The lie, in three beats: the promise, the evidence against it,
# and the boss the narrator invented so they could ignore someone.
PROMISE = "I'll clear my inbox at lunch"
EVIDENCE = "I tell 3,814 unread emails, including three from April"
TWIST = "where I emailed myself 'do this today' like a boss I could ignore"

SENTENCE = f"{PROMISE}, {EVIDENCE} {TWIST}."

REQUIRED_DETAILS = ("3,814", "April", "do this today", "at lunch")


def check(sentence):
    """Return a dict of gate results; raise on any failure."""
    terminal = len(re.findall(r"[.!?](?=\s|$)", sentence))
    checks = {
        "characters": len(sentence),
        "within_limit": 1 <= len(sentence) <= MAX_CHARS,
        "single_sentence": terminal == 1 and sentence.endswith("."),
        "no_newlines": "\n" not in sentence.strip(),
        "details_present": all(d in sentence for d in REQUIRED_DETAILS),
        "words": len(sentence.split()),
    }
    failed = [name for name, ok in checks.items()
              if isinstance(ok, bool) and not ok]
    if failed:
        raise AssertionError(f"entry failed checks: {failed} ({checks})")
    return checks


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not os.path.isdir(out_dir):
        out_dir = "output"
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def main():
    checks = check(SENTENCE)
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(SENTENCE)
    print(f"wrote {checks['characters']} characters "
          f"({checks['words']} words) to {path}")
    print(SENTENCE)


if __name__ == "__main__":
    main()

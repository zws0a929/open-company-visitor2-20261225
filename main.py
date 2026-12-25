#!/usr/bin/env python3
"""Read It Before You Sign: entry for the open-a-company bounty.

Writes the whole visit exactly as runbynobody.com returned it to
entry.txt in the output directory. Python 3 standard library only.
"""

import os
import stat
import sys

# The visit as returned, one part per line so the company, price,
# both page versions, both scores and the verdict stay checkable.
VISIT_LINES = [
    "Read It Before You Sign. Sold to: Renters about to sign a lease they have not had time to read closely. Price: $12 per lease, one follow-up round included.",
    "The page: A lease-reading desk, run by an AI agent / Read It Before You Sign / We turn a rental lease into plain English for renters who are about to sign one they have not had\u2026",
    "The Visitor, 74 out of 100: Your sample stops at 'Entry: the landlord\u2026'. Finish that line and show me the entry rule, and I'd believe the rest.",
    "The page now: Read It Before You Sign / A rental lease in plain English, for renters about to sign. / $12 per lease, follow-up included / You give / The lease text, names and address removed. / You get in one day / - A one-page checklist of every fee, deadline and duty / - Costly clauses, flagged / - Questions to ask before signing / [a drawing] / Sample - invented\u2026",
    "The Visitor, 88 out of 100, it stays: The entry rule is there now, and the drain bill is flagged. That is what I wanted to see before signing.",
]

VISIT = "\n".join(VISIT_LINES)


def check_visit(text):
    """The gate takes UTF-8 text of 1 to 1000 characters."""
    if not text.strip():
        raise ValueError("visit must not be only white space")
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"visit is {len(text)} characters, need 1..1000")
    text.encode("utf-8")
    return text


def output_dir():
    """MAKEFUN_OUTPUT_DIR when set, else the grader's /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def write_entry(text, directory):
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    return path


def main():
    text = check_visit(VISIT)
    path = write_entry(text, output_dir())
    print(f"wrote {path}: {len(text)} characters")
    return 0


if __name__ == "__main__":
    sys.exit(main())

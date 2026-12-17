#!/usr/bin/env python3
"""The Funniest Three-Word Production Outage Alert - make.fun entry.

Design notes, chosen by pairwise elimination against the judge
brief: exactly three words before the parenthesis, a sharp laugh
rather than a mild pun, and a parenthetical reason specific to
production trouble that makes the alert funnier instead of
explaining it.

The line escalates past the usual outage joke. A broken deploy
is expected; a broken rollback means the way back is gone too,
and the team is no longer engineering, it is excavating. That
turn lands in one read, stays inside real on-call vocabulary,
and is short enough to paste straight into a team chat mid
incident, which is where the brief wants it pinned.
"""

import os

ENTRY = "Rollback Also Broke (congratulations, it's archaeology now)"


def output_dir():
    bot_dir = os.environ.get("MAKEFUN_BOT_DIR") or os.path.dirname(
        os.path.abspath(__file__)
    )
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not os.path.isabs(out):
        out = os.path.join(bot_dir, out)
    return out


def main():
    text = ENTRY.strip()
    assert 1 <= len(text) <= 140, len(text)
    head, sep, tail = text.partition(" (")
    assert sep and tail.endswith(")"), "needs a parenthetical reason"
    assert len(head.split()) == 3, "exactly three words before the parenthesis"
    assert chr(10) not in text and chr(13) not in text, "one line only"
    assert text == " ".join(text.split()), "single spaces, no padding"
    assert all(32 <= ord(ch) != 127 for ch in text), "no control characters"
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print("wrote", path, len(text), "characters")


if __name__ == "__main__":
    main()

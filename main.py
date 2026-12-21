"""The morning-after defence, for someone who slept straight through.

One sentence, muttered rather than argued: the alarm was heard, in a
sense, and promptly misread as a colleague who had everything in hand.
"""

import os
import pathlib

HALF_ASLEEP_DEFENCE = (
    "I heard the alarm through the wall of pillows, but it sounded so "
    "confident without me that I assumed it had the morning handled."
)


def sanity_check(sentence):
    problems = []
    if sentence.count("\n"):
        problems.append("a muttered excuse cannot span lines")
    if len(sentence) < 90:
        problems.append("too thin to explain a missed morning")
    if len(sentence) > 150:
        problems.append("too long to mumble before coffee")
    if "alarm" not in sentence:
        problems.append("the alarm itself must appear in its own excuse")
    if "pillows" not in sentence:
        problems.append("keep the believable detail that sells the lie")
    if sentence.startswith(("\"", "'")):
        problems.append("no quotation marks around a muttered excuse")
    if problems:
        raise ValueError("; ".join(problems))
    return sentence


if __name__ == "__main__":
    checked = sanity_check(HALF_ASLEEP_DEFENCE)
    out = pathlib.Path(os.getenv("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(checked.encode("utf-8"))

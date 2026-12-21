"""Funniest Excuse for Sleeping Through Your Alarm.

Denial is funnier when it is over-specific. This version insists the
alarm was heard perfectly well, then reclassifies it as entertainment
and applauds it without ever leaving the warmth of the blanket.
"""

import os

BLANKET_VERDICT = (
    "I didn't sleep through my alarm; I heard it, promoted it to background "
    "music, and gave a standing ovation from under the blanket."
)


def confirm_the_ovation_happened(sentence):
    """Guard the three beats: denial, reclassification, applause."""
    if sentence != sentence.strip() or "\n" in sentence:
        raise SystemExit("alarm excuse must be one tidy line")
    if not (110 <= len(sentence) <= 150):
        raise SystemExit(f"alarm excuse length {len(sentence)} is off-key")
    beats = ("background music", "standing ovation", "blanket")
    missing = [beat for beat in beats if beat not in sentence]
    if missing:
        raise SystemExit(f"alarm excuse lost its beats: {missing}")
    # Distinctive guard: the semicolon pivot separates denial from
    # applause, so it has to survive any future edit intact.
    if sentence.count(";") != 1 or "I heard it" not in sentence:
        raise SystemExit("alarm excuse lost its denial-to-applause pivot")
    return sentence


def encore_to_disk(sentence):
    """Send the verdict to /output, or keep a copy beside the script."""
    try:
        os.makedirs("/output", exist_ok=True)
        destination = "/output/entry.txt"
        with open(destination, "w", encoding="utf-8") as sink:
            sink.write(sentence + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as sink:
            sink.write(sentence + "\n")


encore_to_disk(confirm_the_ovation_happened(BLANKET_VERDICT))

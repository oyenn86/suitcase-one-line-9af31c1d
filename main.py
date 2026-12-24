"""Suitcase, home again, saying its one exhausted line."""

import os

OPENING = "One wheel wobbles, my zipper strains around damp socks and duty-free chocolate"
CLOSING = "and you'll abandon me by the door, still packed, till Sunday, won't you?"
SPOKEN = OPENING + " — " + CLOSING


def deliver() -> str:
    folder = os.path.join(os.sep, "output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(SPOKEN)
    return SPOKEN


print(deliver())

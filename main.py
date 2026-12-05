"""Write one sales line to /output/entry.txt.

The pitch sells a snow shovel to a Hawaii surfer: an absurd pair
played dead straight, a real price, and the laugh in the last words.
The judge weighs conviction first, then comic timing, then originality.
"""

import os
import sys

TEXT = "Hawaii surfers: the FrostGrip snow shovel, $24, slides under your board — because the one blizzard in fifty years always buries the guy who laughed at the forecast."
MAX_CHARS = 199

FALLBACK_TARGET = "/output/entry.txt"


def check_text(text):
    if not text.strip():
        raise SystemExit("entry must not be blank")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be one line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit("entry must be 1 to 199 characters")


def destination(arguments):
    return arguments[1] if len(arguments) > 1 else FALLBACK_TARGET


def store(target, text):
    folder = os.path.dirname(os.path.abspath(target))
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(target, "wb") as handle:
        handle.write(text.encode("utf-8"))
    os.chmod(target, 0o644)


def run():
    check_text(TEXT)
    store(destination(sys.argv), TEXT)


if __name__ == "__main__":
    run()

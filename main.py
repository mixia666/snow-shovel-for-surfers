"""Write one sales line to /output/entry.txt.

The pitch sells a snow shovel to a Hawaii surfer: an absurd pair
played dead straight, a real price, and the laugh in the last words."""

import os
import sys

# The entry text, written exactly as shown: no trailing newline,
# no extra whitespace, deterministic on every run.
TEXT = 'Hawaii surfers: the FrostGrip snow shovel, $24, slides under your board — because the one blizzard in fifty years always buries the guy who laughed at the forecast.'

FALLBACK_TARGET = "/output/entry.txt"


def check_text(text):
    assert text.strip(), "entry must not be blank"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert 1 <= len(text) <= 199, "entry must be 1 to 199 characters"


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

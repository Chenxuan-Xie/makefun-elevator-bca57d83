#!/usr/bin/env python3
"""Union Break Between 9 and 10.

A petty lift explains, in its own voice, why it parked itself
halfway between two floors and refused to budge. The whole entry
is the single sentence stored below; this program just checks the
contest limits and drops that sentence where the judge reads it.
"""

import os
import sys

# The excuse itself. Dave knows what he did.
excuse_sentence = (
    "I stopped between floors 9 and 10 to hold my breath: Dave pressed every button, "
    "ate garlic bread, sighed at floor 3, and called me slow — union break."
)

# Contest ceiling for this bounty, counted in characters.
CHARACTER_CEILING = 160

# Where the sealed scorer looks first, plus a local stand-in so the
# script can be tried on a laptop without root-owned folders.
PRIMARY_DROP = "/output/entry.txt"
FALLBACK_DROP = os.path.join("output", "entry.txt")


def check_the_excuse(sentence):
    """Refuse to ship anything the scorer would mark invalid."""
    problems = []
    if not sentence.strip():
        problems.append("the elevator said nothing at all")
    if "\n" in sentence or "\r" in sentence:
        problems.append("an excuse spread over lines is not one line")
    if len(sentence) > CHARACTER_CEILING:
        problems.append(
            "too long by %d characters" % (len(sentence) - CHARACTER_CEILING)
        )
    if sentence != sentence.strip():
        problems.append("padding around the line wastes the joke")
    return problems


def deliver(sentence):
    """Write the sentence to the judge's folder, or nearby if barred."""
    for target in (PRIMARY_DROP, FALLBACK_DROP):
        folder = os.path.dirname(target)
        try:
            if folder:
                os.makedirs(folder, exist_ok=True)
            with open(target, "w", encoding="utf-8") as handle:
                handle.write(sentence)
            os.chmod(target, 0o644)
            return target
        except OSError:
            continue
    raise RuntimeError("nowhere writable to leave the excuse")


def spare_room(sentence):
    """How many characters the lift left unused, for the log line."""
    return CHARACTER_CEILING - len(sentence)


def run():
    complaints = check_the_excuse(excuse_sentence)
    if complaints:
        for complaint in complaints:
            print("refusing to move:", complaint, file=sys.stderr)
        return 1
    landed = deliver(excuse_sentence)
    print(excuse_sentence)
    print(
        "[%d/%d chars, %d to spare, written to %s]"
        % (len(excuse_sentence), CHARACTER_CEILING, spare_room(excuse_sentence), landed)
    )
    return 0


if __name__ == "__main__":
    sys.exit(run())

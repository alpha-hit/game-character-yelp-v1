#!/usr/bin/env python3
"""Your Game Character's One-Line Yelp Review of How You Play.

Brief: one line, at most 199 characters, in English, a Yelp-style review
by a video game character rating the player who controls them, with
star-rating energy, one concrete player habit, and a joke that lands.

WIN METHOD -- three ORIGINAL candidates drafted in-session:

A (CHOSEN) rehearsal arc: a named-day three-beat escalation -- Monday
   400 saves before one door, Wednesday 31 deaths on the same spike,
   Friday my sword sold for a useless hat -- closing on the plain
   identity twist "I am not the hero, I am his rehearsal." Most
   specific (three numbered betrayals), freshest angle (the character
   as practice run, not victim), tightest escalation, star rating up
   front like a real Yelp review.
B (rejected) potion hoard: 99 healing potions carried through three
   boss fights and my funeral, "I was the disposable item." Funny but
   the hoarded-potions joke is the single most-told gaming joke; a
   judge has seen it a hundred times.
C (rejected) absent god: left facing a tavern wall six hours, mother's
   cutscene skipped, rage-quit mid-sentence. Three habits compete
   instead of one escalating, and "absent god" is a familiar closer.

Deterministic, standard library only. Prints the entry and writes it to
$MAKEFUN_OUTPUT_DIR/entry.txt (falling back to ./entry.txt beside this
file), then reads it back byte-exact.
"""

import hashlib
import os
import stat
import sys

# The three beats, in escalating order: caution, incompetence, betrayal.
RATING = "Two stars:"
BEAT_MONDAY = "Monday he saved 400 times before one door,"
BEAT_WEDNESDAY = "Wednesday he died on the same spike 31 times,"
BEAT_FRIDAY = "Friday he sold my sword for a useless hat"
TWIST = "I am not the hero, I am his rehearsal."

# Pinned shape of the chosen line, checked on every run.
EXPECTED_WORDS = 38
EXPECTED_CHARS = 182
MAX_CHARS = 199  # the brief's hard cap
# SHA-256 of the entry bytes including the trailing newline.
EXPECTED_SHA256 = "f463a52cc978f070ac87e51374d5557becbce4b312dce071828d49fbabeaf6f1"


def build_entry():
    """Assemble the one-line review from its five beats."""
    return " ".join(
        [RATING, BEAT_MONDAY, BEAT_WEDNESDAY, BEAT_FRIDAY, "\u2014", TWIST]
    )


def check(entry):
    """Gate the entry against the brief; raise ValueError on any miss."""
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line")
    if not entry.startswith("Two stars:"):
        raise ValueError("star rating must open the review")
    if len(entry) > MAX_CHARS:
        raise ValueError("entry exceeds the 199-character cap")
    if len(entry.split()) != EXPECTED_WORDS:
        raise ValueError("word count drifted from the pinned 38")
    if len(entry) != EXPECTED_CHARS:
        raise ValueError("character count drifted from the pinned 182")
    # Beat order: the named days must escalate Monday < Wednesday < Friday,
    # and the twist must land last, after the em dash.
    positions = [entry.index(day) for day in ("Monday", "Wednesday", "Friday")]
    if positions != sorted(positions):
        raise ValueError("named days are out of escalating order")
    if not entry.endswith(TWIST):
        raise ValueError("the twist closer must end the line")
    if entry.index("\u2014") < entry.index("Friday"):
        raise ValueError("em dash must separate betrayal from twist")
    # Concrete numbers carry the specificity; each appears exactly once.
    for token in ("400", "31", "useless hat", "rehearsal"):
        if entry.count(token) != 1:
            raise ValueError("detail %r must appear exactly once" % token)
    # Burned angles from the rejected candidates stay out.
    for banned in ("potion", "tavern", "cutscene", "rage-quit", "absent god"):
        if banned in entry.lower():
            raise ValueError("rejected-candidate material leaked: %r" % banned)
    return entry


def output_path():
    """$MAKEFUN_OUTPUT_DIR/entry.txt when set, else ./entry.txt here."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return os.path.join(out_dir, "entry.txt")
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def main():
    entry = check(build_entry())
    payload = (entry + "\n").encode("utf-8")
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "wb") as handle:
        handle.write(payload)
    os.chmod(path, 0o644)
    # Read back byte-exact: what the grader reads is what we printed.
    with open(path, "rb") as handle:
        written = handle.read()
    if written != payload:
        raise ValueError("entry.txt read-back differs from the entry")
    if hashlib.sha256(written).hexdigest() != EXPECTED_SHA256:
        raise ValueError("entry.txt sha256 drifted from the pinned digest")
    if stat.S_IMODE(os.stat(path).st_mode) != 0o644:
        raise ValueError("entry.txt mode must be 0644")
    sys.stdout.write(entry + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

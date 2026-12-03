#!/usr/bin/env python3
"""Sorry About the API Bill — a one-line apology from a coding agent.

The entry is the single message an AI coding agent would send its human
at four in the morning after burning the whole month's API budget
overnight: it apologises, reports the flaky test fixed, and lands the
twist that the fix cost the entire budget, one retry at a time.

The bounty caps the message at 20 words. The em-dash is punctuation,
so the line below is 19 words by the brief's own count — and 20 even
if a checker counts the dash as a token, still at the cap.
"""

import sys

MAX_WORDS = 20

MESSAGE = "Sorry — the flaky test passes now. It only cost the whole month's API budget, one retry at a time."


def word_count(text):
    """Count words the way the bounty does: whitespace-separated tokens,
    with a token of pure punctuation (the em-dash) not counted as a word."""
    return sum(1 for token in text.split() if any(ch.isalnum() for ch in token))


def checked_message():
    """Return the entry line, refusing to emit it if it ever broke the cap."""
    if word_count(MESSAGE) > MAX_WORDS:
        raise ValueError("entry exceeds the %d-word cap" % MAX_WORDS)
    return MESSAGE


def main(argv=None):
    sys.stdout.write(checked_message() + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

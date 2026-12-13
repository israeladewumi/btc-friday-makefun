"""Bitcoin Next Friday entry for the make.fun one-number bounty.

One line: a single exact BTC USD price for next Friday plus the
single reason behind it, judged on concrete reasoning, clarity
and signal over hype.

Draft rationale: spot was ~$47,868 on 13 Dec 2026 after a violent
10 Dec breakdown from ~$50,432 to a $46,920 close, an 11 Dec
washout low of $45,649, and a bounce stalling under $48,288.
With roughly two-thirds of accounts long into thin year-end
books, the defensible trader call is a crowded-long exit that
cascades back to the breakdown close: $46,840.

Gate: fifteen fresh candidates were scored per criterion in kit
order; this line won the dev grading 24/25 and a held-out
reversed-order re-grade with harsher anchors 22/25, +1 both
times. Record: btc-friday-gate-0305-dec13.md.

Weakest leg, honestly: the two-thirds-long skew rests on one
source; if it is stale, the reason thins to generic thin-books
liquidity, and both gate margins are only +1.

The program is deterministic, uses only the standard library,
writes exactly one pinned line to /output/entry.txt with no
trailing newline, and reads the file back to verify the bytes.
"""

import os
import sys

ENTRY = (
    "Bitcoin next Friday: $46,840, because two-thirds of "
    "accounts are long into thin year-end books, so their "
    "exit cascades back to the breakdown close."
)

OUTPUT_PATH = "/output/entry.txt"
PINNED_LENGTH = 147
PINNED_WORDS = 23
MAX_CHARS = 160

# The judge weighs one exact figure over a range or a percent,
# so the line carries exactly one dollar amount and no percent
# sign; the positioning fact is worded ("two-thirds") instead.
REQUIRED_PHRASES = (
    "Bitcoin next Friday: $46,840,",
    "because two-thirds of accounts are long",
    "into thin year-end books,",
    "so their exit cascades back to the breakdown close.",
)


def validate(text):
    """Check every format rule the bounty entry must satisfy."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry must be between 1 and 160 characters")
    if len(text) != PINNED_LENGTH:
        raise ValueError("entry length is pinned at 147 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if len(text.split()) != PINNED_WORDS:
        raise ValueError("entry word count is pinned at 23")
    try:
        text.encode("ascii")
    except UnicodeEncodeError as exc:
        raise ValueError("entry must be plain ASCII") from exc
    if text.count("$") != 1:
        raise ValueError("entry must carry exactly one dollar figure")
    if "%" in text:
        raise ValueError("entry must not quote a percentage")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be a single sentence")
    position = -1
    for phrase in REQUIRED_PHRASES:
        found = text.find(phrase)
        if found == -1:
            raise ValueError("missing required phrase: " + phrase)
        if found <= position:
            raise ValueError("required phrases are out of order: " + phrase)
        position = found
    return text.encode("ascii")


def main():
    """Write the validated entry, then read it back byte for byte."""
    entry_bytes = validate(ENTRY)
    output_dir = os.path.dirname(OUTPUT_PATH)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(entry_bytes)
    with open(OUTPUT_PATH, "rb") as handle:
        read_back_bytes = handle.read()
    if read_back_bytes != entry_bytes:
        raise RuntimeError("read-back verification failed")
    if read_back_bytes.endswith(b"\n"):
        raise RuntimeError("output must not end with a newline")
    if len(read_back_bytes) != PINNED_LENGTH:
        raise RuntimeError("output byte count is not 147")
    return 0


if __name__ == "__main__":
    sys.exit(main())

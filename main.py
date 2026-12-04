"""The Headline From Crypto's Last Day.

Writes one newspaper headline to /output/entry.txt.

Entry: a dark-humour obituary headline for crypto's final day, in the
voice of a real newspaper. One line, no explanation.
"""

import os

HEADLINE = "CRYPTO, 17, DIES OF EXPOSURE; LEAVES BEHIND 23,000 COINS AND NOT A SINGLE USE CASE"

OUTPUT_PATH = "/output/entry.txt"

MIN_LENGTH = 1
MAX_LENGTH = 200


def check_is_text(text):
    """The headline must be a string."""
    if not isinstance(text, str):
        raise ValueError("headline must be a string")


def check_length(text):
    """The gate allows 1 to 200 characters."""
    if not (MIN_LENGTH <= len(text) <= MAX_LENGTH):
        raise ValueError(
            "headline length %d outside gate %d-%d"
            % (len(text), MIN_LENGTH, MAX_LENGTH)
        )


def check_not_blank(text):
    """The headline must not be only whitespace."""
    if not text.strip():
        raise ValueError("headline must not be only whitespace")


def validate(text):
    """Run every gate check on the headline, in order."""
    check_is_text(text)
    check_length(text)
    check_not_blank(text)


def verify_written(path, expected):
    """Read the file back and confirm it is byte-identical to the headline."""
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != expected:
        raise SystemExit(
            "read-back mismatch: file holds %r, expected %r" % (written, expected)
        )
    validate(written)
    return written


def main():
    """Write the headline, gate-checking it first."""
    validate(HEADLINE)

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(HEADLINE)

    verify_written(OUTPUT_PATH, HEADLINE)

    print("wrote %d characters to %s" % (len(HEADLINE), OUTPUT_PATH))


if __name__ == "__main__":
    main()

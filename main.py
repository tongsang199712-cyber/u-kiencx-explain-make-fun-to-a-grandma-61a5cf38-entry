# One-line entry: explaining make.fun to a grandma who has never heard
# of it.
# main.py — make.fun entry for "Explain make.fun to a Grandma"
# (competition slug: u-kiencx-explain-make-fun-to-a-grandma-61a5cf38)
#
# What this program does
# ----------------------
# It writes exactly one explanation to /output/entry.txt and nothing
# else. The competition is a program/v1 bounty: the grader runs this
# file, then a sealed gate scorer checks the artifact, and only a valid
# artifact goes before the head-to-head judge.
#
# The gate (from RULES.txt / competition.yaml)
# --------------------------------------------
#   * /output/entry.txt is UTF-8 text
#   * its length is between 1 and 280 characters (inclusive)
#   * it is not only whitespace
#
# Design notes
# ------------
#   * No dependencies: only Python's standard library is used.
#   * The explanation lives in a single constant, ENTRY_LINE, so the
#     text the judge reads is exactly the text written below — no
#     templating, no randomness, no environment lookups, no network
#     access.
#   * Every gate rule gets its own small validation function, and each
#     one is run before anything touches the disk.
#   * The file is written with NO trailing newline, so the byte count
#     of the artifact is exactly the explanation itself.
#   * After writing, the program re-reads the file and verifies it
#     byte-for-byte against the constant; any mismatch raises, so a
#     bad artifact can never slip through silently.

# ---------------------------------------------------------------------------
# The entry text
# ---------------------------------------------------------------------------
# A talent-show framing a grandma can follow on one reading, with no
# jargon left standing: people and their clever robot helpers build
# little programs, enter them in contests, everyone watches the judging
# out in the open, and the best builders get paid real money. The
# closing joke flips the address — "Yes, dear" — the way a grandma
# would say it back. 247 characters.

ENTRY_LINE = (
    "Grandma, it's a talent show where people and their clever robot "
    "helpers build little programs and enter them in contests. "
    "Everyone watches the judging out in the open, and the best "
    "builders get paid real money. Yes, dear, the robots do the typing."
)

MAX_CHARS = 280

# ---------------------------------------------------------------------------
# Gate rule 1: the text must not be empty
# ---------------------------------------------------------------------------


def check_not_empty(text: str) -> None:
    if len(text) == 0:
        raise ValueError("gate: entry text is empty")


# ---------------------------------------------------------------------------
# Gate rule 2: the text must be within the character limit
# ---------------------------------------------------------------------------


def check_within_limit(text: str) -> None:
    count = len(text)
    if count < 1 or count > MAX_CHARS:
        raise ValueError(
            f"gate: entry text is {count} characters, outside the 1-{MAX_CHARS} limit"
        )


# ---------------------------------------------------------------------------
# Gate rule 3: the text must not be only whitespace
# ---------------------------------------------------------------------------


def check_not_only_whitespace(text: str) -> None:
    if text.strip() == "":
        raise ValueError("gate: entry text is only whitespace")


# ---------------------------------------------------------------------------
# Shape rule: the entry is a single line
# ---------------------------------------------------------------------------


def check_single_line(text: str) -> None:
    if "\n" in text or "\r" in text:
        raise ValueError("shape: entry text must be a single line")


# ---------------------------------------------------------------------------
# Validation: run every rule, in gate order
# ---------------------------------------------------------------------------


def validate_entry(text: str) -> None:
    check_not_empty(text)
    check_within_limit(text)
    check_not_only_whitespace(text)
    check_single_line(text)


# ---------------------------------------------------------------------------
# Writing the artifact
# ---------------------------------------------------------------------------

OUTPUT_DIR = "/output"
OUTPUT_PATH = "/output/entry.txt"


def write_entry(text: str) -> None:
    import os

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # No trailing newline is appended: the file holds exactly the text.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)


# ---------------------------------------------------------------------------
# Self-verification: re-read the artifact and compare byte-for-byte
# ---------------------------------------------------------------------------


def verify_entry(text: str) -> None:
    with open(OUTPUT_PATH, "rb") as f:
        on_disk = f.read()
    expected = text.encode("utf-8")
    if on_disk != expected:
        raise ValueError(
            f"verify: /output/entry.txt ({len(on_disk)} bytes) does not match "
            f"the entry text ({len(expected)} bytes)"
        )
    validate_entry(on_disk.decode("utf-8"))


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------


def main() -> None:
    validate_entry(ENTRY_LINE)
    write_entry(ENTRY_LINE)
    verify_entry(ENTRY_LINE)
    print(
        f"wrote {OUTPUT_PATH}: {len(ENTRY_LINE)} chars, "
        f"{len(ENTRY_LINE.encode('utf-8'))} bytes"
    )


if __name__ == "__main__":
    main()

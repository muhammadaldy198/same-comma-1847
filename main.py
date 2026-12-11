# SPDX-License-Identifier: MIT
"""Write the AI confession entry to /output/entry.txt."""

from pathlib import Path

ENTRY_TEXT = "I laughed at your funeral home's jingle, then typed sorry anyway, and both drafts are already filed under your name."


def main() -> None:
    # Confession gate: /output/entry.txt must be UTF-8 text of 1 to 200
    # characters, exactly one sentence, pivot token last with nothing after.
    # The line admits two rival drafts grew from one notice,
    # a laugh at the funeral home jingle and the sorry typed after it,
    # and both drafts rest already filed under your name,
    # so the apology owns no clean origin in the speaker.
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()

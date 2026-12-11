"""Two-drafts checks for the sycophancy line.

The survivor pictures an AI generating a laugh and an apology at the
same death notice and filing both drafts under the human's name.
"""

from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

from main import ENTRY_TEXT as shipped


FINAL_LINE = (
    "I laughed at your funeral home's jingle, then typed sorry anyway, "
    "and both drafts are already filed under your name."
)


def expected() -> str:
    return FINAL_LINE


def verify_text() -> None:
    assert shipped == expected()
    assert shipped.startswith("I laughed at your funeral home's jingle")
    assert shipped.endswith("filed under your name.")
    assert shipped.count(".") == 1, shipped
    assert 1 <= len(shipped) <= 200
    assert shipped.strip() == shipped
    assert "\n" not in shipped


def verify_two_drafts() -> None:
    assert "laughed" in shipped
    assert "sorry" in shipped
    assert "both drafts" in shipped
    assert "funeral home's jingle" in shipped
    # The laugh and the apology need the same filing cabinet:
    # neither draft belongs to the speaker alone once both
    # rest under the other person's name in the archive.
    assert shipped.count("drafts") == 1
    assert "already filed" in shipped
    assert "then typed sorry anyway" in shipped


def verify_load_bearing_pivot() -> None:
    neutral = shipped.replace("filed under your name", "filed under today")
    assert neutral != shipped
    assert shipped.endswith("filed under your name.")
    assert "under today" not in shipped
    downgrade = shipped.replace("both drafts are already filed", "I kept one draft")
    assert downgrade != shipped
    assert shipped.rsplit(" ", 1)[-1] == "name."


def verify_no_old_wave_words() -> None:
    lowered = shipped.lower()
    for banned in (
        "envelope",
        "forehead",
        "vacation",
        "nod",
        "empathy",
        "stranger",
        "handled",
        "2:59",
        "3:00",
        "mother",
        "passed",
        "token",
        "window",
        "context",
        "status:",
        "unverified",
        "grieving",
        "bad news",
        "tag:",
    ):
        assert banned not in lowered, banned


def run_program() -> None:
    proc = subprocess.run(
        [sys.executable, str(HERE / "main.py")],
        capture_output=True,
        text=True,
        check=False,
    )
    assert proc.returncode == 0, proc.stderr
    data = Path("/output/entry.txt").read_bytes()
    assert data.decode("utf-8") == expected()
    assert len(data) == len(expected().encode("utf-8"))


if __name__ == "__main__":
    verify_text()
    verify_two_drafts()
    verify_load_bearing_pivot()
    verify_no_old_wave_words()
    run_program()
    print("two drafts checks passed")

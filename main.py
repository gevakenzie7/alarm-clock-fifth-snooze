"""Alarm clock text after the fifth snooze, for the make.fun bounty.

The clock stops begging and starts testifying: it has already told
the 9 a.m. meeting, the boss has already replied, and the 11 p.m.
promise is sitting in the drafts folder as evidence.
"""

import os

ENTRY = (
    "Fifth snooze. I told your 9 a.m. meeting you're late; "
    "your boss replied 'again?' Snooze once more and I forward "
    "your 11 p.m. promise."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 139, f"entry is {len(ENTRY)} characters"
    assert "\n" not in ENTRY, "entry must be one line"
    assert ENTRY.startswith("Fifth snooze."), "the fifth snooze opens it"
    assert "9 a.m. meeting" in ENTRY, "the meeting at stake must show"
    assert "boss replied 'again?'" in ENTRY, "the boss already answered"
    assert "11 p.m. promise" in ENTRY, "last night's promise is the leverage"
    assert ENTRY.endswith("promise."), "the sting stays on the last word"

    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        # Local run outside the grading container.
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(ENTRY)


if __name__ == "__main__":
    main()

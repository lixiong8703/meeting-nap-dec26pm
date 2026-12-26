#!/usr/bin/env python3
"""Save the meeting-nap excuse where the scorer looks for it.

Kept deliberately small: import the line, sanity-check it against the
160-character gate and the clean-language brief, then write it out.
"""

import os
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

from line import EXCUSE, MAX_LENGTH

# A short denylist keeps the "clean, everyday humour" brief honest.
ROUGH_WORDS = ("damn", "hell", "stupid", "idiot")


def sanity_check(text: str) -> list[str]:
    issues: list[str] = []
    if len(text) == 0:
        issues.append("excuse is empty")
    if len(text) > MAX_LENGTH:
        issues.append(f"excuse is {len(text)} characters; limit is {MAX_LENGTH}")
    if text.count("\n"):
        issues.append("excuse spills onto more than one line")
    for word in ROUGH_WORDS:
        if word in text.lower():
            issues.append(f"excuse is not clean: contains {word!r}")
    if "slide" not in text.lower():
        issues.append("excuse lost its meeting-room evidence (the slide)")
    return issues


def main() -> int:
    issues = sanity_check(EXCUSE)
    if issues:
        for issue in issues:
            print("check failed:", issue)
        return 1
    out = pathlib.Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(EXCUSE + "\n", encoding="utf-8")
    print(f"ok: {len(EXCUSE)} characters -> {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

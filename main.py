#!/usr/bin/env python3
"""Write one short letter to a friend after a first crypto mistake."""

import os
from pathlib import Path

LETTER = """Hey,
I know that sick, quiet feeling after a first bad buy — checking your phone like the price might apologize if you look again. I did that too, refreshing in the kitchen while pretending I was getting water.

The one thing I kept: before buying, I write one plain sentence saying why. If the honest sentence is 'everyone in the chat is winning,' I don't buy. My mistake wasn't picking wrong; it was borrowing someone else's confidence and calling it a plan.

You don't have to win it back tonight. Close the app, eat something, and let this be tuition you pay only once. Keep the lesson, not the shame: a bad day can teach you without naming you.
— Me"""


def output_path() -> Path:
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return Path(override) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LETTER + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

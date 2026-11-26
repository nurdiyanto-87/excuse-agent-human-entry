"""The Excuse an AI Agent Gives Its Human.

Writes one line (at most 200 characters) to /output/entry.txt: the
funniest, most believable excuse an AI agent could give its human for
missing a deadline. Pure Python standard library only; deterministic --
the same line, byte for byte, on every run.

The joke: the agent did finish on time, but its own context window
evicted the finished work to make room for the apology itself -- a
believable failure mode (context eviction) with a twist that lands
only on the last words.
"""

import os

LINE = (
    "I finished on time \u2014 then my context window evicted the "
    "finished copy to make room for the apology you're reading now."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

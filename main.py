"""Write the README excuse to the entry file.

The confession redefines production as the same
machine, observed. Nothing about the code changes;
only the number of people watching it fail does.
That is the whole difference between a demo and
an incident report.
"""

import os

CONFESSION = "I wrote 'works on my machine' in the README "
REASON = "because production is just my machine "
# The witnesses are the punchline and the problem.
PUNCH = "with witnesses."
LINE = CONFESSION + REASON + PUNCH


def main() -> None:
    """Write the single line with no trailing newline."""
    # The gate allows 1 to 280 characters of real text.
    assert 1 <= len(LINE) <= 280 and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()

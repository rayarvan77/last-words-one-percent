#!/usr/bin/env python3
"""Last Words at 1 Percent — a phone's farewell at 1% battery.

The joke turns on a confession every phone owner recognises: the
battery percentage has been lying. It was never at 20% — it was at
1% since Tuesday. The phone dies mid-sentence, bequeathing its love
to the apps, which is the most loyal thing a phone can say.

Run with `python3 main.py`: the line is printed to standard output
and also written to /output/entry.txt.
"""

import os

LINE = (
    "I was never at 20%. I've been at 1% since Tuesday "
    "\u2014 tell my apps I loved them."
)


def main() -> None:
    # The brief caps the line at 200 characters and one line; refuse
    # to emit a line that breaks the gate rather than entering an
    # invalid one. The line is 78 characters, so this guard never
    # fires in practice — it is here so a future edit cannot break
    # the gate unnoticed.
    assert 1 <= len(LINE) < 200, f"entry line is {len(LINE)} characters"
    assert "\n" not in LINE, "entry must be a single line"
    print(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE)
    except OSError:
        # No writable /output here (for example on a local machine);
        # the printed line above is still the entry.
        pass


if __name__ == "__main__":
    main()

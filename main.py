#!/usr/bin/env python3
"""The funniest one-line excuse an alarm clock gave for not waking you.

The joke is built as a three-beat escalation told by the alarm clock
itself, in the first person. Each beat is stamped with a time exactly
nine minutes after the previous one — 7:00, 7:09, 7:18 — because nine
minutes is the classic snooze interval, so the timestamps alone tell
the reader the button was pressed twice without ever saying so.

Beat one is duty: the clock beeped, it did its job. Beat two drops the
dignity: by the second ring it was begging. Beat three is surrender
and the twist — the clock accepts that it was never really in charge.
The snooze button is the real alarm, the thing that actually decides
when the day starts, and the clock is merely its opening act, warming
up the crowd for the headliner.

Writing the excuse as a tiny resignation speech keeps the whole story
inside a single line: a worker who tried, pleaded, and finally
understood its true place in the hierarchy of the bedside table.
"""

import os

LINE = (
    "At 7:00 I beeped, at 7:09 I begged, at 7:18 I accepted the snooze "
    "button is your real alarm and I'm just its opening act."
)


def write_entry():
    """Write the one-line excuse to the output file.

    Prefers /output/entry.txt; if that directory cannot be created or
    written, falls back to ./output/entry.txt relative to the current
    working directory. Returns the path that was written.
    """
    candidates = ["/output", os.path.join(os.getcwd(), "output")]
    last_error = None
    for directory in candidates:
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(LINE + "\n")
            return path
        except OSError as error:
            last_error = error
    raise last_error


if __name__ == "__main__":
    write_entry()

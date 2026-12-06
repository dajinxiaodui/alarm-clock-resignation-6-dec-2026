#!/usr/bin/env python3
"""Your Alarm Clock's Resignation Letter, In One Line.

Entry for make.fun competition
u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2.

The program writes a single line -- an alarm clock's resignation letter
to the owner who keeps hitting snooze -- to /output/entry.txt.

The line is written in the clock's own voice and works as a real
resignation: it states the resignation, names a last day (Friday,
6:00 a.m. -- the one morning the clock will not be there), airs the
grievance (nine years, 3,285 alarms, 9,412 snoozes, not one
thank-you), and hands the job over (the kettle takes over mornings).
The humour comes from how deadly seriously the clock takes its job,
not from a bolted-on punchline: its replacement boils, it does not beg.

Gate: /output/entry.txt must be UTF-8 text of 1 to 199 characters,
not only white space. The line below is 192 characters.
"""

import os

LINE = (
    "I resign, effective Friday at 6:00 a.m. \u2014 the one morning I will "
    "not be there. Nine years, 3,285 alarms, 9,412 snoozes, and not one "
    "thank-you. The kettle takes over. It boils; it does not beg."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} characters"
    assert LINE.strip(), "line must not be only white space"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Your Alarm Clock Went on Strike - One-Sentence Excuse.

Writes one sentence, in the alarm clock's own aggrieved voice, to
entry.txt in MAKEFUN_OUTPUT_DIR (or /output when unset).

The sentence, 185 characters:
    I'm on strike: you set me for 6:00, slap snooze every nine
    minutes until 7:15, kick me under the bed, then tell your boss
    I'm broken, so today you're late because I'm broken on purpose.

Python 3, standard library only, no network, no input read.
"""

import os

LINE = (
    "I'm on strike: you set me for 6:00, slap snooze every nine minutes "
    "until 7:15, kick me under the bed, then tell your boss I'm broken, "
    "so today you're late because I'm broken on purpose."
)


def main() -> None:
    text = LINE
    assert 1 <= len(text) <= 280, f"line is {len(text)} chars, must be 1-280"
    assert "\n" not in text, "the entry must be one sentence on one line"
    assert text == text.strip(), "the entry must have no leading/trailing whitespace"
    assert text.endswith("."), "the entry must be one finished sentence"
    assert text.count(".") == 1, "the entry must contain exactly one period"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(f"{len(text)} chars")
    print(text)


if __name__ == "__main__":
    main()

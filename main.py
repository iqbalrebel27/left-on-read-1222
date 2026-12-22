#!/usr/bin/env python3
"""Left on Read, One Sentence: Your Funniest Excuse.

Prints exactly one sentence: an excuse for leaving someone on read.
The phone is busy being dad's engine flashlight and the narrator is
frozen on his orders, so replying has to wait. Standard library only;
no input, no files, no network, and any arguments are ignored.
"""

SENTENCE = (
    "sorry, i read it while holding my phone as the flashlight inside "
    "my dad's engine, and he kept saying 'right there, don't move' "
    "like i was part of the toolbox."
)


def main() -> int:
    print(SENTENCE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

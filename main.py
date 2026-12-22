#!/usr/bin/env python3
"""Left on Read, One Sentence: Your Funniest Excuse.

Writes exactly one sentence to entry.txt (four fallback paths) and
prints it: an excuse for leaving someone on read. The phone is busy
being dad's engine flashlight and the narrator is frozen on his
orders, so replying has to wait. Standard library only.
"""

import os

SENTENCE = (
    "sorry, i read it while holding my phone as the flashlight inside "
    "my dad's engine, and he kept saying 'right there, don't move' "
    "like i was part of the toolbox."
)


def main() -> int:
    text = SENTENCE.strip()
    assert "\n" not in text
    paths = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        paths.append(os.path.join(env_dir, "entry.txt"))
    paths += ["/output/entry.txt", os.path.join("output", "entry.txt"),
              "entry.txt"]
    for path in paths:
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(text + "\n")
        except OSError:
            continue
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

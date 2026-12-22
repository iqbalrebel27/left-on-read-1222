#!/usr/bin/env python3
"""Left on Read, One Sentence: Your Funniest Excuse.

Writes exactly one sentence to entry.txt (four fallback paths) and
prints it: an excuse for leaving someone on read. Both of the
narrator's hands are on the rope holding Uncle Ray's boat at the dock
while Ray is still at the snack bar, so replying has to wait.
Standard library only.
"""

import os

# Round-2 rewrite (rank 439/4,448): both hands explicitly tied to the
# rope, a named third party (Uncle Ray), the consequence still running
# ("he's still at the snack bar"), and the betrayal twist last.
SENTENCE = (
    "sorry, i read it with both hands on the rope keeping uncle ray's "
    "boat at the dock, and he's still at the snack bar yelling "
    "'don't let go, you're doing great'."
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

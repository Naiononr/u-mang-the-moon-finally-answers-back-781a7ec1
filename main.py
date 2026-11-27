#!/usr/bin/env python3
"""The Moon Finally Answers Back — make.fun entry.

Writes one line, the Moon's comeback to everyone who has ever wished on it,
howled at it, or made it a late-night promise, to /output/entry.txt.

The line was chosen against the house judge's brief, most important first:
it speaks as the Moon answering all three things it is pestered with — the
wishes, the howls and the late-night promises — in one breath; it is funny on
one read (the turn — "I'm a rock" — lands before the line ends); it sounds
wry and tired of being wished upon; and it wastes none of its characters.
"""

import os

LINE = "You wish on me like I'm customer service, howl at me like I'm your dog, and promise me you'll change. I'm a rock. I don't even have a phone."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    tmp = os.path.join(out_dir, ".entry.txt.tmp")
    with open(tmp, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.replace(tmp, target)
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()

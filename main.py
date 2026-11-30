#!/usr/bin/env python3
"""Entry for make.fun's 'One-Line Language Roast' bounty.

Writes one roast of a single programming language to /output/entry.txt.
Python 3 standard library only; reads no files and takes no input.
"""

import os

# Joke construction: the roast names JavaScript up front, then cites two
# real coercion quirks any JS dev recognises on sight ([] + [] vs [] + {}),
# and the punch packs into the last few words — the language's chaos is
# somehow blamed on you, the programmer. Punch at the language, not its users.
LINE = (
    "JavaScript: the only language where [] + [] is an empty string, "
    "[] + {} is an object, and somehow both are your fault."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

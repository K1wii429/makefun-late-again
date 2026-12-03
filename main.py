#!/usr/bin/env python3
"""Write the funniest one-line late excuse to $MAKEFUN_OUTPUT_DIR/entry.txt.

Standard library only, no network access. Deterministic: two runs produce
byte-identical output.
"""

import os
import stat

ENTRY = "I set five alarms. They formed a union and agreed to let me sleep in."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()

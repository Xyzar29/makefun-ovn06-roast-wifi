#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Wi-Fi.

Writes a single brutal Wi-Fi roast (<=180 chars) to /output/entry.txt.
The output directory comes from MAKEFUN_OUTPUT_DIR when set, else /output.
"""

import os

ROAST = (
    "My Wi-Fi took six minutes to buffer a 240p video, "
    "then offered me an upgrade to the same speed, but faster."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = ROAST.strip()
    written = text + "\n"
    assert 1 <= len(written) <= 180, f"entry.txt is {len(written)} chars, must be 1-180"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(written)


if __name__ == "__main__":
    main()

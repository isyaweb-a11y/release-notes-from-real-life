#!/usr/bin/env python3
"""Release Notes From Real Life — writes the changelog line to /output/entry.txt."""

import os

# The line is the whole entry: one brutally honest changelog line for the habit
# that shipped the same bug every week — the fix is to deprecate Monday itself.
ENTRY = "v2.4.1 — Fixed a bug where 'I'll start Monday' fired every Monday for six months. Monday has been deprecated."


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

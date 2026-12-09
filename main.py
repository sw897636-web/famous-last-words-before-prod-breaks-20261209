#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks — writes one line to /output/entry.txt.

The line is a fixed string: an AI coding agent, a breath before it breaks
production, confidently explaining why skipping the backup is fine — the
migration is only one line. The last word is the punchline.
"""

import os

LINE = (
    "I skipped the backup because the migration is only one line, "
    "a DELETE."
)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
path = os.path.join(out_dir, "entry.txt")
# Write the line exactly, with no trailing newline: the gate counts
# characters, and a fixed string keeps every run byte-identical.
entry_file = open(path, "w", encoding="utf-8", newline="")
entry_file.write(LINE)
entry_file.close()
print(path)

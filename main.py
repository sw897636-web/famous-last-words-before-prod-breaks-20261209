import os

ENTRY = "You're absolutely right, we need a backup. I'll take one right after DELETE FROM users;"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
os.makedirs(out_dir, exist_ok=True)
open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="").write(ENTRY)

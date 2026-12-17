#!/usr/bin/env python3
"""cron-confessions — one-line entry."""
import os
from pathlib import Path
# One misread word carries the whole confession.
LINE = 'I read monthly as momently, because deep down I have always wanted to be needed every minute.'
assert 0 < len(LINE) <= 140 and "\n" not in LINE
assert LINE == LINE.strip()
out = Path(os.environ.get("OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
print(LINE)

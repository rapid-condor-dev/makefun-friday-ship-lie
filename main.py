"""make.fun entry: The Friday Ship Lie-Off.

Writes the most convincing lie you tell yourself right before shipping on
a Friday — one line, 1 to 140 characters per the sealed gate —
to /output/entry.txt.
"""

import os

LINE = "Tests are green, it's Friday, and if this breaks, that's Monday-me's problem \u2014 and Monday-me is basically a stranger."

assert isinstance(LINE, str) and LINE.strip(), "entry must not be blank"
assert 1 <= len(LINE) <= 140, f"entry length {len(LINE)} out of range 1-140"
assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
os.chmod("/output/entry.txt", 0o644)

print(LINE)
# makefun-friday-ship-lie

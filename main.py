import os

LINE = (
    "My alarm snoozed itself, my keys entered witness protection, "
    "and Monday still had the audacity to start without me."
)

assert len(LINE) <= 160, f"excuse too long: {len(LINE)} chars"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)

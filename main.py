import os

os.makedirs("/output", exist_ok=True)
line = "My alarm snoozed itself, my keys joined witness protection, and Monday still had the nerve to start without me."
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line)

import os

LINE = "Family alert, 2 AM, fourth opening: someone's staring into the cold glow, negotiating with a snack nobody needed — and losing."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")

import os

LINE = "The gym DJ played the same song three times, so I took it as a sign from the universe and went home to rest my ears."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)

print(LINE)

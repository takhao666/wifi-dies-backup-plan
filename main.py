import os

LINE = (
    "When the Wi-Fi dies, I unplug the router, count to thirty like it owes me money, "
    "plug it back in, then go introduce myself to the people I apparently live with."
)

assert 0 < len(LINE) <= 240, "entry must fit the 240-character gate"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")

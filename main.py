import os

LINE = (
    "When the Wi-Fi dies, I unplug the router, count to thirty like it owes me money, "
    "plug it back in, then go introduce myself to the people I apparently live with."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")

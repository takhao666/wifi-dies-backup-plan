"""Wi-Fi dies one-sentence backup plan entry (max 240 characters)."""

import os

LINE = (
    "When the Wi-Fi dies, I unplug the router, count to thirty like it owes me money, "
    "plug it back in, then go introduce myself to the people I apparently live with."
)
assert "\n" not in LINE and len(LINE) <= 240, f"line must be one line <=240 chars, got {len(LINE)}"


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    payload = LINE.strip() + "\n"
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(payload)
    print(payload, end="")


if __name__ == "__main__":
    main()

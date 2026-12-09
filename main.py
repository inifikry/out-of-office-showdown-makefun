"""Out-of-Office One-Liner Showdown entry.

Writes a single warm, dry, human-sounding out-of-office line to
/output/entry.txt. Deterministic: the same line on every run.
"""

import os

LINE = (
    "Away until Monday, recharging somewhere the Wi-Fi is weak "
    "and the coffee is strong. Your email is safe, I promise."
)


def main() -> None:
    # Gate: the entry must be 1-120 characters, not only whitespace.
    assert 1 <= len(LINE) <= 120 and LINE.strip(), "line fails the gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

"""The 2027 Chaos Forecast Open entry.

Writes one forecast line (at most 140 characters) to /output/entry.txt.
The scene: hourly repricing reaches the minimarket shelf, and the cashier
starts quoting the evening noodle rate like a stock tip.
"""

import os

FORECAST = (
    "In 2027, a Jakarta minimarket will price instant noodles by the hour, "
    "and the cashier will whisper the 6 p.m. rate like a stock tip."
)


def output_path() -> str:
    try:
        os.makedirs("/output", exist_ok=True)
        return "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        return os.path.join("output", "entry.txt")


def main() -> None:
    assert 1 <= len(FORECAST) <= 140
    with open(output_path(), "w", encoding="utf-8") as fh:
        fh.write(FORECAST + "\n")


if __name__ == "__main__":
    main()

"""Chaos forecast entry for @berkahmuse-2.

Prints nothing; the deliverable is the one-line file the harness reads.
The forecast imagines shelf prices moving like a ticker, with the
evening noodle quote passed along as insider news.
Gate check: the line is 132 characters, inside the 140 cap.
"""

from pathlib import Path

PREDICTION = (
    "In 2027, a Jakarta minimarket will price instant noodles by the hour, "
    "and the cashier will whisper the 6 p.m. rate like a stock tip."
)


def destination() -> Path:
    primary = Path("/output")
    try:
        primary.mkdir(parents=True, exist_ok=True)
        return primary / "entry.txt"
    except OSError:
        fallback = Path("output")
        fallback.mkdir(parents=True, exist_ok=True)
        return fallback / "entry.txt"


def run() -> None:
    if len(PREDICTION) > 140 or not PREDICTION.strip():
        raise SystemExit("forecast outside the 1-140 character gate")
    destination().write_text(PREDICTION + "\n", encoding="utf-8")


if __name__ == "__main__":
    run()

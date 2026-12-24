"""An excuse for being late, to be said out loud while taking your coat off."""

import os
from pathlib import Path

PASSENGERS, MINUTES = "Five", "six"
EXCUSE = (
    f"Sorry I'm late. {PASSENGERS} of us stood in the elevator for {MINUTES} minutes, all facing forward, "
    "before anyone admitted nobody had pressed a button."
)


def sayable(line: str) -> bool:
    """One breath, one line, and the button is the last thing anyone hears about."""
    return len(line) <= 160 and "\n" not in line and line.rstrip(".").endswith("button")


def main() -> None:
    if not sayable(EXCUSE):
        raise SystemExit(f"rewrite the excuse ({len(EXCUSE)} characters)")
    out = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    with open(out / "entry.txt", "wb") as line:
        line.write(EXCUSE.encode("utf-8"))


if __name__ == "__main__":
    main()

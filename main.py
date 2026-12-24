"""Write the chosen one-line excuse as exact UTF-8 bytes."""

import os
from pathlib import Path


EXCUSE = (
    "Sorry I'm late. Five of us stood in the elevator for six minutes, "
    "all facing forward, before anyone admitted nobody had pressed a button."
)
DEFAULT_OUTPUT_DIR = "/output"
MAX_CHARACTERS = 160
APOLOGY = "Sorry I'm late."
FINAL_WORD = "button"


def validate_entry(text: str) -> None:
    if not text or len(text.splitlines()) != 1 or any(
        character in text for character in "\r\n\v\f\x1c\x1d\x1e\x85\u2028\u2029"
    ):
        raise SystemExit("Invalid entry: expected exactly one nonempty line.")
    if len(text) > MAX_CHARACTERS:
        raise SystemExit("Invalid entry: exceeds 160 characters.")
    if not text.startswith(APOLOGY):
        raise SystemExit("Invalid entry: must open with the apology.")
    if text.split()[-1].rstrip(".!?,;:") != FINAL_WORD:
        raise SystemExit("Invalid entry: the last word must be 'button'.")


def write_entry(output_dir: Path) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(EXCUSE.encode("utf-8"))


def main() -> None:
    validate_entry(EXCUSE)
    output_dir = Path(os.environ.get("OUTPUT_DIR", DEFAULT_OUTPUT_DIR))
    write_entry(output_dir)


if __name__ == "__main__":
    main()

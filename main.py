"""Your Fridge Writes Your Dating Profile: write the line to entry.txt."""
import os
from pathlib import Path

LINE = (
    "His fridge vouches for him: he buys kale like a man with plans, "
    "ignores it like a rumour, and kept a jar of pickles through two "
    "breakups \u2014 the pickles stayed."
)


def output_dir() -> Path:
    # Grader mounts /output; local runs may redirect via the env var.
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def emit() -> None:
    out = output_dir()
    try:
        out.mkdir(parents=True, exist_ok=True)
        (out / "entry.txt").write_text(LINE, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    emit()

import os
from pathlib import Path

LINE = (
    "You taped 'DO NOT TOUCH' to the jar in all caps, "
    "so I obeyed the font and ate it in lowercase."
)


def write_entry():
    """Write the excuse; the warning was loud, the eating was not."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    return LINE


def main():
    line = write_entry()
    print(line)
    print(len(line))


if __name__ == "__main__":
    main()

import os
from pathlib import Path

ENTRY = "Ghosted. One bar reads everything, replies to nothing."


def main() -> None:
    word, _, note = ENTRY.partition(". ")
    assert " " not in word and len(note.split()) <= 8 and len(ENTRY) <= 180
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

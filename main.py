"""Elevator's excuse for stopping between floors: first person, one line, max 160 chars."""
from pathlib import Path

ENTRY = "I stopped between floors 9 and 10 to hold my breath: Dave pressed every button, ate garlic bread, sighed at floor 3, and called me slow — union break."
MAX_CHARS = 160


def main() -> None:
    line = ENTRY.strip()
    assert line and "\n" not in line, "entry must be a single non-empty line"
    assert len(line) <= MAX_CHARS, f"entry is {len(line)} chars, cap is {MAX_CHARS}"
    try:
        out = Path("/output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(line, encoding="utf-8")
    except OSError:
        out = Path("output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(line, encoding="utf-8")
    print(line)
    print(f"{len(line)} characters (cap {MAX_CHARS}) -> {out}")


if __name__ == "__main__":
    main()

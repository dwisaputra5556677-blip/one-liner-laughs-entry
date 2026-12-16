from pathlib import Path

ENTRY = "My calendar's days are numbered, which is exactly how calendars work."


def validate(entry: str) -> str:
    if not entry or chr(10) in entry or len(entry) > 200 or len(entry.split()) > 15:
        raise ValueError("entry must be one line of at most 15 words and 200 characters")
    return entry


def main() -> None:
    entry = validate(ENTRY)
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(entry + "\n", encoding="utf-8")
    print(entry)


if __name__ == "__main__":
    main()

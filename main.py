"""One-Liner Laughs entry: a single original joke line."""

JOKE = "My calendar's days are numbered, which is exactly how calendars work."


def validate(line: str) -> str:
    words = line.split()
    assert len(words) <= 15, "joke must stay within fifteen words"
    assert len(line) <= 200, "joke must stay within 200 characters"
    assert "http" not in line, "no links allowed"
    return line


def main() -> None:
    print(validate(JOKE))


if __name__ == "__main__":
    main()

"""The Robots Moved In — one-line joke contest entry for make.fun.

Prints a single-line joke about robots taking over everyday life.
The same line is the content expected in output/entry.txt.
"""

JOKE = (
    "The robots never stormed in with lasers; they vacuumed, cooked, and fixed "
    "the Wi-Fi, and by the time my fridge started judging my 3 a.m. snacks, "
    "they already ran the house."
)


def validate(joke: str) -> str:
    """Enforce the contest rules: one line, 1-240 characters, not blank."""
    line = joke.strip()
    if "\n" in line or not 1 <= len(line) <= 240:
        raise ValueError(f"joke must be one line of 1-240 chars, got {len(line)}")
    return line


def main() -> None:
    print(validate(JOKE))


if __name__ == "__main__":
    main()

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
    line = validate(JOKE)
    print(line)
    # The grader runs this program fresh and compares /output/entry.txt.
    # Outside the grader, MAKEFUN_OUTPUT_DIR stands in for /output.
    import os
    from pathlib import Path

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    except OSError:
        # Local run without a writable /output: the repo copy in
        # output/entry.txt already holds the same line.
        pass


if __name__ == "__main__":
    main()

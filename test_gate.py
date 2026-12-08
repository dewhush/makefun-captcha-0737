#!/usr/bin/env python3
"""Gate tests: invalid entries must raise AssertionError."""

from main import ENTRY, MAX_LEN, validate_entry


def rejects(entry: str) -> None:
    try:
        validate_entry(entry)
    except AssertionError:
        return
    raise AssertionError(f"validate_entry accepted invalid entry: {entry!r}")


def main() -> None:
    validate_entry(ENTRY)
    rejects("")
    rejects("   \t ")
    rejects("a" * (MAX_LEN + 1))
    rejects("two\nlines")
    rejects("two\rlines")
    assert len(ENTRY) + 1 <= MAX_LEN, "line plus trailing newline must fit 200 chars"
    print("gate ok")


if __name__ == "__main__":
    main()

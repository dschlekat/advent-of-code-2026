"""Common utility functions for Advent of Code solutions."""

from pathlib import Path


def parse_input(filepath: str | Path) -> list[str]:
    """
    Parse an input `txt` file, returning the contents as a list of strings.

    Parameters
    ----------
    filepath : str
        The filepath of the input file, usually `inputs/dayXX.txt`.

    Returns
    -------
    list[int]
        The contents of the input file with each line as a list element.
    """
    return Path(filepath).read_text().strip().splitlines()


def parse_ints(strings: list[str]) -> list[int]:
    """Parse a list of strings into a list of integers."""
    return [int(s) for s in strings]

"""Common utility functions for Advent of Code solutions."""

from pathlib import Path


def parse_input(filepath: str | Path) -> list[str]:
    """
    Parse an input `txt` file, returning the contents.

    Parameters
    ----------
    filepath : str
        The filepath of the input file, usually `inputs/dayXX.txt`.

    Returns
    -------
    list of str
        The contents of the input file.
    """
    return Path(filepath).read_text().strip().splitlines()

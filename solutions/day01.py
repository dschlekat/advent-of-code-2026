"""Solution to Day 01."""

from aoc26.utils import parse_input, parse_ints


def rank_ids(ids: list[int], descending: bool = True) -> list[tuple[int, int]]:
    """
    Given a list of IDs, counts the IDs by occurrence, then returns a ranked
    list of (id, count) pairs. Descending order by default.
    """
    counts = {}
    for i in ids:
        counts[i] = counts.get(i, 0) + 1

    ranked = sorted(
        counts.items(), key=lambda pair: pair[1], reverse=descending
    )

    return ranked


def prod(ints: list[int]) -> int:
    """Computes the product of all integers within a given list."""
    product = 1

    for i in ints:
        product *= i

    return product


def part1(lines: list[str]) -> int:
    ids = parse_ints(lines)

    ranked = rank_ids(ids)
    top_3 = [pair[0] for pair in ranked[:3]]
    ans = prod(top_3)

    return ans


def part2(lines: list[str]) -> int:
    ids = parse_ints(lines)

    ranked = rank_ids(ids, descending=False)
    bottom_3 = [pair[0] for pair in ranked[:3]]
    ans = prod(bottom_3)

    return ans


if __name__ == "__main__":
    lines = parse_input("inputs/day01.txt")

    ans1 = part1(lines)
    ans2 = part2(lines)

    print(f"Answer to part 1: {ans1}")
    print(f"Answer to part 2: {ans2}")

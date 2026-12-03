"""Solution to Day 02."""

from aoc26.utils import parse_input

POS_MAP = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
SORT_MAP = POS_MAP
SORT_MAP["r"] = 6


def distance(lines: list[str], count: int = 0, pos0: int = 0) -> int:
    pos = pos0

    for line in lines:
        new_pos = POS_MAP[line]
        mod = new_pos - pos
        if mod > 0:
            count += new_pos - pos
        else:
            count += len(POS_MAP) + mod
        pos = new_pos

    return count


def part1(lines: list[str]) -> int:
    return distance(lines)


def part2(lines: list[str]) -> int:
    sorted_lines = sorted(lines, key=SORT_MAP.get, reverse=True)
    return distance(sorted_lines)


if __name__ == "__main__":
    lines = parse_input("inputs/day02.txt")
    lines = [str(s) for s in lines[0]]

    ans1 = part1(lines)
    ans2 = part2(lines)

    print(f"Answer to part 1: {ans1}")
    print(f"Answer to part 2: {ans2}")

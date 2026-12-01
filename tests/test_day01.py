from solutions.day01 import part1, part2, prod, rank_ids

SAMPLE_IDS = [
    57,
    57,
    55,
    57,
    76,
    78,
    57,
    45,
    43,
    78,
    43,
    76,
    43,
    78,
    57,
    45,
    57,
    76,
    43,
    43,
    76,
]

SAMPLE_LINES = [str(i) for i in SAMPLE_IDS]

RANKED_IDS = [(57, 6), (43, 5), (76, 4), (78, 3), (45, 2), (55, 1)]

TOP_IDS = [57, 43, 76]

TOP_PROD = 186276

BOTTOM_PROD = 193050


def test_rank_ids():
    assert rank_ids(SAMPLE_IDS) == RANKED_IDS
    assert rank_ids(SAMPLE_IDS, descending=False) == RANKED_IDS[::-1]


def test_prod():
    assert prod(TOP_IDS) == TOP_PROD


def test_part1():
    assert part1(SAMPLE_LINES) == TOP_PROD


def test_part2():
    assert part2(SAMPLE_LINES) == BOTTOM_PROD

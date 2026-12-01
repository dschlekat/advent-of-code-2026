from aoc26.utils import parse_input, parse_ints


def test_parse_input(tmp_path):
    sample_file = tmp_path / "sample.txt"
    sample_file.write_text("line 1\nline 2\n")
    assert parse_input(sample_file) == ["line 1", "line 2"]


def test_parse_ints():
    sample = ["1", "2"]
    assert parse_ints(sample) == [1, 2]

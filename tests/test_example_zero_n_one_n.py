import pytest

from examples import zero_n_one_n


def test_accepts_one_zero_followed_by_one_one() -> None:
    assert zero_n_one_n.build().deltaHat("01") is True


@pytest.mark.parametrize("n", [2, 3, 10, 100])
def test_accepts_equal_nonempty_blocks(n: int) -> None:
    assert zero_n_one_n.build().deltaHat("0" * n + "1" * n) is True


@pytest.mark.parametrize(
    "w",
    ["", "0", "1", "00", "11", "001", "011", "00011", "00111", "10", "0101", "00110"],
)
def test_rejects_strings_outside_the_language(w: str) -> None:
    assert zero_n_one_n.build().deltaHat(w) is False


def test_resets_between_accepted_and_rejected_inputs() -> None:
    tm = zero_n_one_n.build()

    for w, expected in [("000111", True), ("001", False), ("01", True), ("", False)]:
        assert tm.deltaHat(w) is expected

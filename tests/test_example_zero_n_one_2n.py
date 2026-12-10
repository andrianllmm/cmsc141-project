import pytest

from examples import zero_n_one_2n


@pytest.mark.parametrize("w", ["011", "001111", "000111111"])
def test_accepts_twice_as_many_ones(w: str) -> None:
    assert zero_n_one_2n.build().deltaHat(w) is True


@pytest.mark.parametrize(
    "w", ["", "0", "1", "01", "0111", "0011", "00111", "0011111", "110", "0110"]
)
def test_rejects_strings_outside_the_language(w: str) -> None:
    assert zero_n_one_2n.build().deltaHat(w) is False

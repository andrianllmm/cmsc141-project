import pytest

from examples import zero_n_one_n_two_n
from multitape_tm import MultiTapeTM


@pytest.fixture
def tm() -> MultiTapeTM:
    return zero_n_one_n_two_n.build()


@pytest.mark.parametrize("w", ["012", "001122", "000111222"])
def test_accepts_equal_counts_in_order(tm, w):
    assert tm.deltaHat(w) is True


@pytest.mark.parametrize(
    "w",
    ["", "0", "01", "0012", "0112", "0122", "021", "102", "210", "012012", "3"],
)
def test_rejects_everything_else(tm, w):
    assert tm.deltaHat(w) is False

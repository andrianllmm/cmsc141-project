import pytest

from examples import nbit_addition
from multitape_tm import MultiTapeTM


@pytest.fixture
def nbit_addition_tm() -> MultiTapeTM:
    return nbit_addition.build()


@pytest.mark.parametrize(
    ("w", "total"),
    [
        ("0+0=", "0"),
        ("1+1=", "10"),
        ("01+10=", "11"),
        ("11+01=", "100"),
        ("101+011=", "1000"),
        ("1111+1111=", "11110"),
    ],
)
def test_writes_sum_on_tape_3(nbit_addition_tm, w, total):
    assert nbit_addition_tm.deltaHat(w) is True
    assert "".join(nbit_addition_tm.tapes[2]).strip("B") == total


@pytest.mark.parametrize("w", ["10+11", "1+10=", "10+1="])
def test_rejects_missing_equals_or_unequal_lengths(nbit_addition_tm, w):
    assert nbit_addition_tm.deltaHat(w) is False

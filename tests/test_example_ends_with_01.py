import pytest

from examples import ends_with_01
from multitape_tm import MultiTapeTM


@pytest.fixture
def ends_with_01_tm() -> MultiTapeTM:
    return ends_with_01.build()


@pytest.mark.parametrize("w", ["01", "1101", "001", "0101"])
def test_accepts_ending_in_01(ends_with_01_tm, w):
    assert ends_with_01_tm.deltaHat(w) is True


@pytest.mark.parametrize("w", ["", "0", "1", "10", "011", "0110"])
def test_rejects_not_ending_in_01(ends_with_01_tm, w):
    assert ends_with_01_tm.deltaHat(w) is False

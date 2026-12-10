import pytest

from examples import wcw
from multitape_tm import MultiTapeTM


@pytest.fixture
def wcw_tm() -> MultiTapeTM:
    return wcw.build()


@pytest.mark.parametrize("w", ["c", "0c0", "1c1", "01c01", "0110c0110"])
def test_accepts_wcw(wcw_tm, w):
    assert wcw_tm.deltaHat(w) is True


@pytest.mark.parametrize(
    "w",
    [
        "",  # no c
        "01",  # no c
        "0c1",  # mismatch
        "01c10",  # reversed copy
        "0c00",  # second half longer
        "00c0",  # second half shorter
        "cc",  # extra c
        "0c0c0",  # extra c
    ],
)
def test_rejects_non_wcw(wcw_tm, w):
    assert wcw_tm.deltaHat(w) is False


def test_reruns_on_same_machine(wcw_tm):
    assert wcw_tm.deltaHat("01c01") is True
    assert wcw_tm.deltaHat("0c1") is False
    assert wcw_tm.deltaHat("1c1") is True

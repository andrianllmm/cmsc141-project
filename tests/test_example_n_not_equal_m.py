import runpy
from pathlib import Path

import pytest

EXAMPLE = Path(__file__).resolve().parents[1] / "examples" / "n-not-equal-m.py"


@pytest.mark.parametrize("n", range(5))
@pytest.mark.parametrize("m", range(5))
def test_accepts_exactly_unequal_counts(n: int, m: int) -> None:
    """Accept ordered blocks exactly when their counts differ, allowing zero."""
    machine = runpy.run_path(str(EXAMPLE))["build"]()
    word = "0" * n + "1" * m

    assert machine.deltaHat(word) is (n != m), f"n={n}, m={m}, input={word!r}"


@pytest.mark.parametrize(
    "word", ["10", "010", "101", "0101", "00110", "001110", "110", "0a1"]
)
def test_rejects_invalid_order_or_symbols(word: str) -> None:
    """Reject strings outside 0*1* even when the counts differ."""
    machine = runpy.run_path(str(EXAMPLE))["build"]()

    assert machine.deltaHat(word) is False

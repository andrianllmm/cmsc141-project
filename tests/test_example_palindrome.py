from itertools import product

import pytest

from examples.palindrome import build


@pytest.mark.parametrize("w", ["", "0", "1", "00", "11", "010", "101", "0110", "1001"])
def test_accepts_palindromes(w: str) -> None:
    assert build().deltaHat(w) is True


@pytest.mark.parametrize("w", ["01", "10", "001", "011", "0101", "0010", "0100"])
def test_rejects_non_palindromes(w: str) -> None:
    assert build().deltaHat(w) is False


def test_matches_palindrome_definition_for_short_binary_strings() -> None:
    tm = build()
    for length in range(8):
        for symbols in product("01", repeat=length):
            w = "".join(symbols)
            assert tm.deltaHat(w) is (w == w[::-1]), w


def test_preserves_input_and_copies_it_to_second_tape() -> None:
    tm = build()

    assert tm.deltaHat("0110") is True
    assert tm.k == 2
    assert "".join(tm.tapes[0]).strip(tm.blank) == "0110"
    assert "".join(tm.tapes[1]).strip(tm.blank) == "0110"


def test_accepts_long_palindrome_with_sufficient_steps() -> None:
    w = "01" * 100 + "10" * 100

    assert build().deltaHat(w, maxSteps=3 * len(w) + 3) is True

"""Two-tape TM that accepts binary palindromes, including the empty string."""

from multitape_tm import MultiTapeTM, State


def build() -> MultiTapeTM:
    """Return a machine that copies, rewinds tape 2, then compares opposite ways."""
    copy = State("copy")
    rewind = State("rewind")
    compare = State("compare")
    accept = State("accept")

    copy.setNext(
        {
            ("0", "B"): [(copy, [("0", "R"), ("0", "R")])],
            ("1", "B"): [(copy, [("1", "R"), ("1", "R")])],
            ("B", "B"): [(rewind, [("B", "S"), ("B", "L")])],
        }
    )
    rewind.setNext(
        {
            ("B", "0"): [(rewind, [("B", "S"), ("0", "L")])],
            ("B", "1"): [(rewind, [("B", "S"), ("1", "L")])],
            ("B", "B"): [(compare, [("B", "L"), ("B", "R")])],
        }
    )
    # Missing rules for unequal symbols make the machine reject on a mismatch.
    compare.setNext(
        {
            ("0", "0"): [(compare, [("0", "L"), ("0", "R")])],
            ("1", "1"): [(compare, [("1", "L"), ("1", "R")])],
            ("B", "B"): [(accept, [("B", "S"), ("B", "S")])],
        }
    )

    return MultiTapeTM([copy, rewind, compare, accept], ["accept"], ["0", "1"], k=2)

"""Two-tape TM that accepts binary palindromes, including the empty string."""

from multitape_tm import MultiTapeTM, State


def build() -> MultiTapeTM:
    """Return a machine that copies, rewinds tape 2, then compares opposite ways."""
    q0 = State("q0")  # Copy tape 1 onto tape 2.
    q1 = State("q1")  # Rewind tape 2 to its left blank.
    q2 = State("q2")  # Compare tape 1 backward with tape 2 forward.
    q3 = State("q3")  # Accept the input.

    q0.setNext(
        {
            ("0", "B"): [(q0, [("0", "R"), ("0", "R")])],  # Copy 0. Move both right.
            ("1", "B"): [(q0, [("1", "R"), ("1", "R")])],  # Copy 1. Move both right.
            ("B", "B"): [(q1, [("B", "S"), ("B", "L")])],  # Start rewinding tape 2.
        }
    )
    q1.setNext(
        {
            ("B", "0"): [(q1, [("B", "S"), ("0", "L")])],  # Skip 0 left on tape 2.
            ("B", "1"): [(q1, [("B", "S"), ("1", "L")])],  # Skip 1 left on tape 2.
            ("B", "B"): [(q2, [("B", "L"), ("B", "R")])],  # Start at opposite ends.
        }
    )
    # Missing rules for unequal symbols make the machine reject on a mismatch.
    q2.setNext(
        {
            ("0", "0"): [(q2, [("0", "L"), ("0", "R")])],  # Match 0. Move left/right.
            ("1", "1"): [(q2, [("1", "L"), ("1", "R")])],  # Match 1. Move left/right.
            ("B", "B"): [(q3, [("B", "S"), ("B", "S")])],  # Both scans ended. Accept.
        }
    )

    return MultiTapeTM([q0, q1, q2, q3], ["q3"], ["0", "1"], k=2)

"""Two-tape TM that accepts 0^n 1^(2n) for n >= 1."""

from multitape_tm import MultiTapeTM, State


def build() -> MultiTapeTM:
    """Return a machine that matches each leading 0 with two following 1s."""
    q0 = State("q0")  # Copy the 0s onto tape 2.
    q1 = State("q1")  # Match the first 1 of a pair.
    q2 = State("q2")  # Match the second 1 of a pair.
    q3 = State("q3")  # Accept the input.

    q0.setNext(
        {
            ("0", "B"): [(q0, [("0", "R"), ("0", "R")])],  # Copy 0. Move both right.
            ("1", "B"): [(q1, [("1", "S"), ("B", "L")])],  # Revisit the last 0.
        }
    )
    # Missing rules make the machine reject when 1s or 0s run out first.
    q1.setNext(
        {
            ("1", "0"): [(q2, [("1", "R"), ("0", "S")])],  # First 1. Keep the 0.
            ("B", "B"): [(q3, [("B", "S"), ("B", "S")])],  # Both ended. Accept.
        }
    )
    q2.setNext(
        {
            ("1", "0"): [(q1, [("1", "R"), ("B", "L")])],  # Second 1. Next 0.
        }
    )

    return MultiTapeTM([q0, q1, q2, q3], ["q3"], ["0", "1"], k=2)

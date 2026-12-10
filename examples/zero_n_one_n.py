"""2-tape TM that accepts 0^n 1^n for n >= 1."""

from multitape_tm import MultiTapeTM, State


def build() -> MultiTapeTM:
    """Return a machine that matches each leading 0 with a following 1."""
    q0, q1, q2 = State("q0"), State("q1"), State("q2")
    q0.setNext(
        {
            ("0", "B"): [(q0, [("0", "R"), ("0", "R")])],  # count the zeros
            ("1", "B"): [(q1, [("1", "S"), ("B", "L")])],  # revisit the last zero
        }
    )
    q1.setNext(
        {
            ("1", "0"): [(q1, [("1", "R"), ("B", "L")])],  # match one pair
            ("B", "B"): [(q2, [("B", "S"), ("B", "S")])],  # both counts exhausted
        }
    )
    return MultiTapeTM([q0, q1, q2], ["q2"], ["0", "1"], k=2)

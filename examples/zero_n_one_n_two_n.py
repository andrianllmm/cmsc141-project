"""3-tape TM for 0^n 1^n 2^n (n ≥ 1)."""

from multitape_tm import MultiTapeTM, State


def build() -> MultiTapeTM:
    """Return the 0^n 1^n 2^n machine."""
    q0, q1, q2, q3 = State("q0"), State("q1"), State("q2"), State("q3")
    # copy 0 to tape2
    q0.setNext(
        {
            ("0", "B", "B"): [(q0, [("0", "R"), ("0", "R"), ("B", "S")])],  # copy 0
            ("1", "B", "B"): [(q1, [("1", "S"), ("B", "L"), ("B", "S")])],  # go to q1
        }
    )
    # copy 1 to tape3
    q1.setNext(
        {
            ("1", "0", "B"): [(q1, [("1", "R"), ("0", "S"), ("1", "R")])],  # copy 1
            ("2", "0", "B"): [(q2, [("2", "S"), ("0", "S"), ("B", "L")])],  # go to q2
        }
    )
    # count
    q2.setNext(
        transitions={
            ("2", "0", "1"): [(q2, [("2", "R"), ("0", "L"), ("1", "L")])],  # count
            ("B", "B", "B"): [(q3, [("B", "S"), ("B", "S"), ("B", "S")])],  # accept
        }
    )
    return MultiTapeTM([q0, q1, q2, q3], ["q3"], ["0", "1", "2"], k=3)

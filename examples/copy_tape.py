"""2-tape TM that copies the input from tape 1 to tape 2. Accepts every string."""

from multitape_tm import MultiTapeTM, State


def build() -> MultiTapeTM:
    """Return the copy machine."""
    q0, q1 = State("q0"), State("q1")
    q0.setNext(
        {
            ("0", "B"): [(q0, [("0", "R"), ("0", "R")])],  # copy 0
            ("1", "B"): [(q0, [("1", "R"), ("1", "R")])],  # copy 1
            ("B", "B"): [(q1, [("B", "S"), ("B", "S")])],  # input ended: accept
        }
    )
    return MultiTapeTM([q0, q1], ["q1"], ["0", "1"], k=2)

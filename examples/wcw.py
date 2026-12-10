"""2-tape TM that accepts wcw, where w is in {0,1}*."""

from multitape_tm import MultiTapeTM, State


def build() -> MultiTapeTM:
    """Return the wcw machine."""
    q0, q1, q2, q3 = State("q0"), State("q1"), State("q2"), State("q3")
    # copy w1 from tape1 to tape2
    q0.setNext(
        {
            ("0", "B"): [(q0, [("0", "R"), ("0", "R")])],  # copy 0
            ("1", "B"): [(q0, [("1", "R"), ("1", "R")])],  # copy 1
            ("c", "B"): [(q1, [("c", "S"), ("B", "L")])],  # found c: rewind tape 2
        }
    )
    # rewind tape2
    q1.setNext(
        transitions={
            ("c", "0"): [(q1, [("c", "S"), ("0", "L")])],
            ("c", "1"): [(q1, [("c", "S"), ("1", "L")])],
            ("c", "B"): [(q2, [("c", "R"), ("B", "R")])],
        }
    )
    # compare w1 and w2
    q2.setNext(
        transitions={
            ("0", "0"): [(q2, [("0", "R"), ("0", "R")])],
            ("1", "1"): [(q2, [("1", "R"), ("1", "R")])],
            ("B", "B"): [(q3, [("B", "L"), ("B", "L")])],
        }
    )
    return MultiTapeTM([q0, q1, q2, q3], ["q3"], ["0", "1", "c"], k=2)

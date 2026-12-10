"""1-tape TM that accepts strings over {0,1} ending in 01."""

from multitape_tm import MultiTapeTM, State


def build() -> MultiTapeTM:
    """Return the ends-with-01 machine."""
    q0, q1, q2, q3 = State("q0"), State("q1"), State("q2"), State("q3")
    # go to the end of the input
    q0.setNext(
        {
            ("0",): [(q0, [("0", "R")])],
            ("1",): [(q0, [("1", "R")])],
            ("B",): [(q1, [("B", "L")])],
        }
    )
    # last symbol must be 1
    q1.setNext({("1",): [(q2, [("1", "L")])]})
    # second to last symbol must be 0
    q2.setNext({("0",): [(q3, [("0", "L")])]})
    return MultiTapeTM([q0, q1, q2, q3], ["q3"], ["0", "1"], k=1)

from multitape_tm import MultiTapeTM, State


def build() -> MultiTapeTM:
    """Return with 2k 0s and 2k + 1 1s"""

    q0, q1, q2, q3 = State("q0"), State("q1"), State("q2"), State("q3")
    q_a = State("q_a")

    """
   q0: Even, Even
   q1: Odd, Even
   q2: Even, Odd
   q3: Odd, Odd
   """

    q0.setNext(
        {
            ("0",): [(q1, [("0", "R")])],
            ("1",): [(q2, [("1", "R")])],
        }
    )
    q1.setNext(
        {
            ("0",): [(q0, [("0", "R")])],
            ("1",): [(q3, [("1", "R")])],
        }
    )
    q3.setNext(
        {
            ("0",): [(q2, [("0", "R")])],
            ("1",): [(q1, [("1", "R")])],
        }
    )
    q2.setNext(
        {
            ("0",): [(q3, [("0", "R")])],
            ("1",): [(q0, [("1", "R")])],
            ("B",): [(q_a, [("B", "S")])],
        }
    )

    return MultiTapeTM(
        [q0, q1, q2, q3, q_a],
        ["q_a"],
        k=1,
    )

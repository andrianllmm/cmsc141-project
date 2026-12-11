from multitape_tm import MultiTapeTM, State

# m != n for (0^n 1^m)


def build() -> MultiTapeTM:

    q0, q1, q2, q3 = State("q0"), State("q1"), State("q2"), State("q3")
    q4 = State("q4")

    q0.setNext(
        {
            ("0", "B"): [(q0, [("0", "R"), ("0", "R")])],
            ("1", "B"): [(q1, [("1", "S"), ("B", "L")])],
            ("B", "B"): [(q3, [("B", "S"), ("B", "L")])],
        }
    )
    q1.setNext(
        {
            ("1", "0"): [(q1, [("1", "R"), ("0", "L")])],
            ("B", "0"): [(q4, [("B", "S"), ("0", "S")])],
            ("1", "B"): [(q2, [("1", "R"), ("B", "S")])],
        }
    )
    q2.setNext(
        {
            ("1", "B"): [(q2, [("1", "R"), ("B", "S")])],
            ("B", "B"): [(q4, [("B", "S"), ("B", "S")])],
        }
    )
    q3.setNext(
        {
            ("B", "0"): [(q4, [("B", "S"), ("0", "S")])],
        }
    )

    return MultiTapeTM([q0, q1, q2, q3], ["q4"], ["0", "1"], k=2)

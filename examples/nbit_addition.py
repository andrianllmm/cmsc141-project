"""3-tape TM that adds two n-bit binary numbers x+y= and writes the sum on tape 3."""

from multitape_tm import MultiTapeTM, State


def build() -> MultiTapeTM:
    """Return the n-bit addition machine."""
    q0, q1, q2, q3, q4, qf = (
        State("q0"),
        State("q1"),
        State("q2"),
        State("q3"),
        State("q4"),
        State("qf"),
    )
    # skip x on tape 1
    q0.setNext(
        {
            ("0", "B", "B"): [(q0, [("0", "R"), ("B", "S"), ("B", "S")])],
            ("1", "B", "B"): [(q0, [("1", "R"), ("B", "S"), ("B", "S")])],
            ("+", "B", "B"): [(q1, [("+", "R"), ("B", "S"), ("B", "S")])],
        }
    )
    # move y from tape 1 to tape 2
    q1.setNext(
        {
            ("0", "B", "B"): [(q1, [("B", "R"), ("0", "R"), ("B", "S")])],
            ("1", "B", "B"): [(q1, [("B", "R"), ("1", "R"), ("B", "S")])],
            ("=", "B", "B"): [(q2, [("B", "L"), ("=", "S"), ("B", "S")])],
        }
    )
    # go back to the right end of x
    q2.setNext(
        {
            ("B", "=", "B"): [(q2, [("B", "L"), ("=", "S"), ("B", "S")])],
            ("+", "=", "B"): [(q3, [("B", "L"), ("B", "L"), ("B", "S")])],
        }
    )
    # add right to left with no carry
    q3.setNext(
        {
            ("0", "0", "B"): [(q3, [("0", "L"), ("0", "L"), ("0", "L")])],
            ("1", "0", "B"): [(q3, [("1", "L"), ("0", "L"), ("1", "L")])],
            ("0", "1", "B"): [(q3, [("0", "L"), ("1", "L"), ("1", "L")])],
            ("1", "1", "B"): [(q4, [("1", "L"), ("1", "L"), ("0", "L")])],
            ("B", "B", "B"): [(qf, [("B", "S"), ("B", "S"), ("B", "S")])],
        }
    )
    # add right to left with carry 1; a leftover carry becomes the leading 1
    q4.setNext(
        {
            ("0", "0", "B"): [(q3, [("0", "L"), ("0", "L"), ("1", "L")])],
            ("1", "0", "B"): [(q4, [("1", "L"), ("0", "L"), ("0", "L")])],
            ("0", "1", "B"): [(q4, [("0", "L"), ("1", "L"), ("0", "L")])],
            ("1", "1", "B"): [(q4, [("1", "L"), ("1", "L"), ("1", "L")])],
            ("B", "B", "B"): [(qf, [("B", "S"), ("B", "S"), ("1", "S")])],
        }
    )
    return MultiTapeTM([q0, q1, q2, q3, q4, qf], ["qf"], ["0", "1", "+", "="], k=3)

from multitape_tm import State


def test_delta_returns_transitions_for_read_symbols():
    q0, q1 = State("q0"), State("q1")
    q0.setNext({("0", "B"): [(q1, [("0", "R"), ("X", "R")])]})

    assert q0.delta(("0", "B")) == [(q1, [("0", "R"), ("X", "R")])]


def test_delta_accepts_list_of_symbols():
    q0, q1 = State("q0"), State("q1")
    q0.setNext({("0", "B"): [(q1, [("0", "R"), ("X", "R")])]})

    assert q0.delta(["0", "B"]) == [(q1, [("0", "R"), ("X", "R")])]


def test_delta_returns_empty_list_when_no_transition():
    assert State("q0").delta(("1", "1")) == []


def test_setNext_adds_to_existing_transitions():
    q0, q1 = State("q0"), State("q1")
    q0.setNext({("0", "B"): [(q1, [("0", "R"), ("X", "R")])]})
    q0.setNext({("1", "B"): [(q1, [("1", "S"), ("B", "L")])]})

    assert set(q0.next) == {("0", "B"), ("1", "B")}

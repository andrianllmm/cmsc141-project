import pytest

from examples import copy_tape
from multitape_tm import MultiTapeTM, State


@pytest.fixture
def copy_tm() -> MultiTapeTM:
    return copy_tape.build()


@pytest.fixture
def only_zeros() -> MultiTapeTM:
    """Accepts 0*; gets stuck (rejects) on any 1."""
    q0, q1 = State("q0"), State("q1")
    q0.setNext(
        {
            ("0", "B"): [(q0, [("0", "R"), ("B", "S")])],
            ("B", "B"): [(q1, [("B", "S"), ("B", "S")])],
        }
    )
    return MultiTapeTM([q0, q1], ["q1"], k=2)


@pytest.mark.parametrize("w", ["", "0", "0110"])
def test_deltaHat_accepts(copy_tm, w):
    assert copy_tm.deltaHat(w) is True


def test_deltaHat_writes_on_every_tape(copy_tm):
    copy_tm.deltaHat("0110")

    assert "".join(copy_tm.tapes[1]).strip("B") == "0110"


@pytest.mark.parametrize("w", ["1", "01", "001"])
def test_deltaHat_rejects_when_stuck(only_zeros, w):
    assert only_zeros.deltaHat(w) is False


def test_deltaHat_rejects_when_machine_loops_past_max_steps():
    q0 = State("q0")
    q0.setNext({("B", "B"): [(q0, [("B", "S"), ("B", "S")])]})
    tm = MultiTapeTM([q0], ["q1"], k=2)

    assert tm.deltaHat("", maxSteps=10) is False


def test_deltaHat_accepts_within_exactly_max_steps(only_zeros):
    # "000" needs 4 transitions: three 0s, then the blank
    assert only_zeros.deltaHat("000", maxSteps=4) is True


def test_deltaHat_rejects_one_step_short(only_zeros):
    assert only_zeros.deltaHat("000", maxSteps=3) is False


def test_deltaHat_stops_after_max_steps():
    q0 = State("q0")
    q0.setNext({("B", "B"): [(q0, [("B", "R"), ("B", "S")])]})
    tm = MultiTapeTM([q0], ["q1"], k=2)
    tm.load("")
    start = tm.tapeHead[0]

    tm.deltaHat("", maxSteps=10)

    assert tm.tapeHead[0] - start == 10


def test_deltaHat_accepts_when_start_state_is_final():
    q0 = State("q0")
    tm = MultiTapeTM([q0], ["q0"], k=2)

    assert tm.deltaHat("", maxSteps=0) is True


def test_deltaHat_resets_tapes_between_runs(copy_tm):
    copy_tm.deltaHat("0110")
    copy_tm.deltaHat("1")

    assert "".join(copy_tm.tapes[1]).strip("B") == "1"


def test_deltaHat_show_prints_every_configuration(only_zeros, capsys):
    # "0" takes q0 -> q0 -> q1: three configurations
    only_zeros.deltaHat("0", show=True)

    assert capsys.readouterr().out.count("State:") == 3


def test_deltaHat_is_silent_without_show(only_zeros, capsys):
    only_zeros.deltaHat("0")

    assert capsys.readouterr().out == ""


def test_state_starts_at_first_state(copy_tm):
    assert copy_tm.state is copy_tm.q[0]


def test_deltaHat_tracks_current_state(copy_tm):
    copy_tm.deltaHat("01")

    assert copy_tm.state.name == "q1"


def test_load_puts_input_on_tape_1_and_blanks_elsewhere(copy_tm):
    copy_tm.load("01")

    tape1, tape2 = copy_tm.tapes
    h1, h2 = copy_tm.tapeHead
    assert tape1[h1 : h1 + 2] == ["0", "1"]
    assert tape1[:h1] == ["B", "B"]
    assert tape1[h1 + 2 :] == ["B", "B"]
    assert set(tape2) == {"B"}
    assert tape2[h2] == "B"


def test_load_has_one_tape_per_k():
    q0 = State("q0")
    tm = MultiTapeTM([q0], ["q0"], k=3)
    tm.load("0")

    assert len(tm.tapes) == 3
    assert len(tm.tapeHead) == 3


def test_move_grows_tape_past_left_end(copy_tm):
    copy_tm.load("")
    for _ in range(3):
        copy_tm.move(0, "L")

    tape, head = copy_tm.tapes[0], copy_tm.tapeHead[0]
    assert 0 <= head < len(tape)
    assert tape[head] == "B"


def test_move_grows_tape_past_right_end(copy_tm):
    copy_tm.load("")
    for _ in range(5):
        copy_tm.move(0, "R")

    tape, head = copy_tm.tapes[0], copy_tm.tapeHead[0]
    assert 0 <= head < len(tape)
    assert tape[head] == "B"


def test_move_stay_keeps_head(copy_tm):
    copy_tm.load("01")
    before = copy_tm.tapeHead[0]
    copy_tm.move(0, "S")

    assert copy_tm.tapeHead[0] == before


def test_constructor_deep_copies_states():
    q0, q1 = State("q0"), State("q1")
    q0.setNext({("B", "B"): [(q1, [("B", "S"), ("B", "S")])]})
    tm = MultiTapeTM([q0, q1], ["q1"], k=2)
    q0.next.clear()

    assert tm.deltaHat("") is True


def test_check_reports_wrong_tape_count(capsys):
    q0 = State("q0")
    q0.setNext({("0",): [(q0, [("0", "R")])]})
    MultiTapeTM([q0], ["q0"], k=2)

    assert "error" in capsys.readouterr().out.lower()


def test_check_reports_invalid_move(capsys):
    q0 = State("q0")
    q0.setNext({("0", "B"): [(q0, [("0", "U"), ("B", "S")])]})  # ty: ignore[invalid-argument-type]
    MultiTapeTM([q0], ["q0"], k=2)

    assert "error" in capsys.readouterr().out.lower()


def test_check_is_silent_for_valid_machine(copy_tm, capsys):
    assert capsys.readouterr().out == ""


def test_show_prints_state_and_every_tape(copy_tm, capsys):
    copy_tm.load("01")
    copy_tm.show(copy_tm.q[0])

    out = capsys.readouterr().out
    assert "q0" in out
    assert out.lower().count("tape") == 2

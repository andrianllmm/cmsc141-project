from collections.abc import Sequence
from copy import deepcopy
from typing import ClassVar

from .state import Move, State


class MultiTapeTM:
    """A deterministic Turing machine with k tapes and one head per tape.

    Tape 1 holds the input; the other tapes start blank. Each tape is padded
    with blanks on both ends so it behaves like an infinite tape.
    """

    MOVES: ClassVar[dict[Move, int]] = {"L": -1, "R": 1, "S": 0}

    def __init__(
        self,
        q: Sequence[State],
        f: Sequence[str],
        sigma: Sequence[str] = ("0", "1"),
        k: int = 2,
        blank: str = "B",
    ) -> None:
        """
        Args:
            q: States; the first is the start state.
            f: Names of the final states.
            sigma: Input alphabet symbols.
            k: Number of tapes.
            blank: Blank tape symbol.
        """
        self.q = deepcopy(q)  # states copied together so links stay intact
        self.f = list(f)
        self.sigma = list(sigma)
        self.k = k
        self.blank = blank
        self.tapes: list[list[str]] = []
        self.tapeHead: list[int] = []
        self.state = self.q[0]  # current state; spec IX also calls this tapeHead
        self.check()

    def check(self) -> None:
        """Print an error for each transition with bad symbols or tape count."""
        raise NotImplementedError

    def load(self, w: str) -> None:
        """Put `w` on tape 1, blank the other tapes, and reset all heads."""
        raise NotImplementedError

    def move(self, i: int, direction: Move) -> None:
        """Move head `i`, growing tape `i` with a blank if it walks off an end."""
        raise NotImplementedError

    def show(self, state: State) -> None:
        """Print the current state and every tape with its head marked."""
        raise NotImplementedError

    def deltaHat(self, w: str, show: bool = False, maxSteps: int = 1000) -> bool:
        """Run the machine on `w`. Return True if accepted, False otherwise."""
        raise NotImplementedError

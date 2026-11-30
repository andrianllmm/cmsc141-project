from collections.abc import Sequence
from typing import Literal, TypeAlias

Move: TypeAlias = Literal["L", "R", "S"]
Action: TypeAlias = tuple[str, Move]  # (write, move) for one tape
Transition: TypeAlias = tuple["State", list[Action]]
Reads: TypeAlias = tuple[str, ...]  # symbols read on all k tapes


class State:
    """A state of a multitape TM.

    `next` maps the tuple of symbols read on all k tapes to a list of
    transitions. Each transition is `(State, [(write, move), ...])`, one
    `(write, move)` pair per tape, where move is "L", "R" or "S".
    """

    def __init__(self, name: str) -> None:
        """
        Args:
            name: State name, e.g. "q0".
        """
        self.name = name
        self.next: dict[Reads, list[Transition]] = {}

    def delta(self, symbols: Sequence[str]) -> list[Transition]:
        """Return the transitions for the symbols read on all tapes."""
        raise NotImplementedError

    def setNext(self, transitions: dict[Reads, list[Transition]]) -> None:
        """Set transitions: {(read1, read2, ...): [(State, [(write, move), ...])]}."""
        raise NotImplementedError

    def __repr__(self) -> str:
        return f"State({self.name!r})"

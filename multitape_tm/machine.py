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
        """Print an error for each transition with a wrong tape count or bad move."""
        for state in self.q:
            for reads, transitions in state.next.items():
                where = f"{state.name} on {reads}"
                if len(reads) != self.k:
                    print(f"Error: {where} reads {len(reads)} tapes, not {self.k}")
                for _nextState, actions in transitions:
                    if len(actions) != self.k:
                        print(
                            f"Error: {where} acts on {len(actions)} tapes, not {self.k}"
                        )
                    for _write, move in actions:
                        if move not in self.MOVES:
                            print(f"Error: {where} has invalid move {move!r}")

    def load(self, w: str) -> None:
        """Put `w` on tape 1, blank the other tapes, and reset all heads."""
        input_tape = (
            [self.blank, self.blank] + list(w) + [self.blank, self.blank]
        )  # [B, B, w, B, B]

        blank_tapes: list[list[str]] = []

        """ Visualization:
        Tape 1:
            ["B", "B", "?", "?", "B", "B"]

        Tape 2:
            ["B", "B", "B", "B", "B", "B"]
        """
        for _i in range(self.k - 1):
            blank_tapes.append([self.blank] * len(input_tape))

        self.tapes = [input_tape] + blank_tapes
        # Read the first 2 elements instead of the first two B's
        self.tapeHead = [2] * self.k

    def move(self, i: int, direction: Move) -> None:
        """Move head `i`, growing tape `i` with a blank if it walks off an end."""
        tape = self.tapes[i]
        self.tapeHead[i] += self.MOVES[direction]

        """ Left movement at head index 0
        Before:
            Tape: ["B", "B", "0", "B"]
        After: 
            Tape: ["B", "B", "B", "0", "B"]
        """
        # Left movement
        if self.tapeHead[i] < 0:
            tape.insert(0, self.blank)
            self.tapeHead[i] = 0
        # Right movement
        elif self.tapeHead[i] >= len(tape):
            tape.append(self.blank)

    def show(self, state: State) -> None:
        """Print the current state and every tape with its head marked."""
        print(f"State: {state.name}")

        for i, tape in enumerate(self.tapes):
            cells = tape.copy()  # preserve the old tape
            head = self.tapeHead[i]
            cells[head] = f"[{cells[head]}]"
            print(f"Tape {i + 1}: {''.join(cells)}")

    def deltaHat(self, w: str, show: bool = False, maxSteps: int = 1000) -> bool:
        """Run the machine on `w`. Return True if accepted, False otherwise.

        Args:
            w: Input string, placed on tape 1.
            show: Print the state and tapes at every step.
            maxSteps: Reject after this many steps, in case the machine loops.
        """
        self.load(w)
        self.state = self.q[0]
        steps = 0

        if show:
            self.show(self.state)

        while self.state.name not in self.f:
            if steps == maxSteps:
                return False  # ran past maxSteps

            # Read the symbol under every head
            reads = [self.tapes[i][self.tapeHead[i]] for i in range(self.k)]
            transitions = self.state.delta(reads)
            if not transitions:
                return False  # stuck: no rule for these symbols

            nextState, actions = transitions[0]  # deterministic: one rule
            for i, (write, direction) in enumerate(actions):
                self.tapes[i][self.tapeHead[i]] = write
                self.move(i, direction)
            self.state = nextState
            steps += 1

            if show:
                self.show(self.state)

        return True

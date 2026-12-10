from collections.abc import Sequence
from copy import deepcopy
from typing import ClassVar

from .state import Move, State


class MultiTapeTM:
    """A deterministic Turing machine with k tapes and one head per tape.

    Tape 1 holds the input; the other tapes start blank. Each tape is padded
    with blanks on both ends so it behaves like an infinite tape.
    """

    # How far each move shifts a head along its tape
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
        # Tapes and heads stay empty until load() fills them on each run
        self.tapes: list[list[str]] = []
        self.tapeHead: list[int] = []

        self.state = self.q[0]  # current state; spec IX also calls this tapeHead

        # Warn early about rules that don't fit this machine
        self.check()

    def check(self) -> None:
        """Print an error for each transition with a wrong tape count or bad move."""
        for state in self.q:
            for reads, transitions in state.next.items():
                where = f"{state.name} on {reads}"
                # A rule must read one symbol per tape
                if len(reads) != self.k:
                    print(f"Error: {where} reads {len(reads)} tapes, not {self.k}")

                for _nextState, actions in transitions:
                    # ...and give one (write, move) per tape
                    if len(actions) != self.k:
                        print(
                            f"Error: {where} acts on {len(actions)} tapes, not {self.k}"
                        )

                    # ...and only use the moves L, R, or S
                    for _write, move in actions:
                        if move not in self.MOVES:
                            print(f"Error: {where} has invalid move {move!r}")

    def load(self, w: str) -> None:
        """Put `w` on tape 1, blank the other tapes, and reset all heads.

        Example with w = "01" and k = 2 (head cell in brackets):
            Tape 1: B B [0] 1 B B
            Tape 2: B B [B] B B B
        """
        # Two blanks on each side of w, so the tape starts as B B w B B
        input_tape = [self.blank, self.blank] + list(w) + [self.blank, self.blank]

        # The other tapes are all blanks, as long as tape 1
        blank_tapes: list[list[str]] = []
        for _i in range(self.k - 1):
            blank_tapes.append([self.blank] * len(input_tape))

        self.tapes = [input_tape] + blank_tapes
        # Index 2 skips the two leading blanks, so heads start on w's first symbol
        self.tapeHead = [2] * self.k

    def move(self, i: int, direction: Move) -> None:
        """Move head `i`, growing tape `i` with a blank if it walks off an end.

        Example of moving L from the left end (head cell in brackets):
            Before: [B] B 0 B
            After:  [B] B B 0 B
        """
        tape = self.tapes[i]
        self.tapeHead[i] += self.MOVES[direction]

        # Walked off the left end: add a blank in front; the head stays at index 0
        if self.tapeHead[i] < 0:
            tape.insert(0, self.blank)
            self.tapeHead[i] = 0
        # Walked off the right end: add a blank at the back for the head to land on
        elif self.tapeHead[i] >= len(tape):
            tape.append(self.blank)

    def deltaHat(self, w: str, show: bool = False, maxSteps: int = 1000) -> bool:
        """Run the machine on `w`. Return True if accepted, False otherwise.

        Args:
            w: Input string, placed on tape 1.
            show: Print every step and the tapes.
            maxSteps: Reject after this many steps, in case the machine loops.
        """
        # Start fresh: w on tape 1, heads reset, back in the start state
        self.load(w)
        self.state = self.q[0]
        steps = 0

        # Show the starting tapes before any step
        if show:
            print(f"Step 0: start in {self.state.name}")
            self.showTapes()

        # Keep stepping until the machine reaches a final state
        while self.state.name not in self.f:
            # Give up on machines that never halt
            if steps == maxSteps:
                return False

            # Read the symbol under every head and find the matching rule
            reads = [self.tapes[i][self.tapeHead[i]] for i in range(self.k)]
            transitions = self.state.delta(reads)
            if not transitions:
                return False  # stuck: no rule for these symbols

            # Follow the rule: on each tape, write a symbol then move the head
            nextState, actions = transitions[0]  # deterministic: one rule
            for i, (write, direction) in enumerate(actions):
                self.tapes[i][self.tapeHead[i]] = write
                self.move(i, direction)

            # Count the step, for the maxSteps limit and the printed trace
            steps += 1

            # Print the rule just applied and the updated tapes
            if show:
                writes = formatSymbols([write for write, _move in actions])
                moves = formatSymbols([move for _write, move in actions])
                print(
                    f"Step {steps}: {self.state.name} reads {formatSymbols(reads)} -> "
                    f"{nextState.name}, writes {writes}, moves {moves}"
                )
                self.showTapes()

            # Enter the next state (after printing, which shows the old state)
            self.state = nextState

        # Only a final state ends the loop, so w is accepted
        return True

    def showTapes(self) -> None:
        """Print every tape with its head's cell in brackets."""
        for i, tape in enumerate(self.tapes):
            cells = tape.copy()  # mark the head without changing the tape
            head = self.tapeHead[i]
            cells[head] = f"[{cells[head]}]"
            print(f"  Tape {i + 1}: {' '.join(cells)}")

    def showTable(self) -> None:
        """Print the transition table and the final states."""
        # Header row, then one row per rule
        print(f"{'State':<7}{'Reads':<{self.k * 3 + 2}}{'Next':<6}Writes, Moves")
        for state in self.q:
            for reads, transitions in state.next.items():
                for nextState, actions in transitions:
                    # Split each rule's actions into its writes and its moves
                    writes = formatSymbols([write for write, _move in actions])
                    moves = formatSymbols([move for _write, move in actions])
                    print(
                        f"{state.name:<7}{formatSymbols(reads):<{self.k * 3 + 2}}"
                        f"{nextState.name:<6}{writes}, {moves}"
                    )
        print(f"Final states: {', '.join(self.f)}")


def formatSymbols(symbols: Sequence[str]) -> str:
    """Format symbols as a tuple, e.g. ["0", "B"] -> "(0, B)"."""
    return f"({', '.join(symbols)})"

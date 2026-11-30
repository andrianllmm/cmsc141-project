"""Defense workspace: encode the given problem's machine and test strings here.

Finished example machines belong in `examples/`, not here.
"""

from multitape_tm import MultiTapeTM


def build() -> MultiTapeTM:
    """Build the machine for the defense problem."""
    # q0 = State("q0") ...
    # q0.setNext({(read1, read2): [(next, [(write1, move1), (write2, move2)])]})
    raise NotImplementedError


def main() -> None:
    tm = build()
    for w in [""]:  # strings for the defense problem
        print(repr(w), tm.deltaHat(w, show=True))


if __name__ == "__main__":
    main()

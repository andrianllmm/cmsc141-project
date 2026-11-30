# cmsc141-project

CMSC 141 Final Project: **XII. Multitape Turing Machine**.

## Spec

Implement a Multitape TM as classes. The spec builds it up in layers: DFA (I) → DPDA (VI) → LBA (VIII) → DTM (IX) → Multitape TM (XII). Below is everything those layers require, already combined.

Do the main work (setting up the machine and accepting or rejecting strings) **outside** the classes.

### Class `State`

Variables:
- `name`: the state's name.
- `next`: the state's row of the transition table, as a dict.
  - Key: the tuple of symbols read on all k tapes, e.g. `('0', 'B')`.
  - Value: the next state(s) plus a `(write, move)` pair for each tape, where move is `L`, `R` or `S` (stay).

Functions:
- `State(String)`: constructor that sets the name.
- `[(State, [(write, move), ...])] delta(symbols)`: returns the transitions for the symbols read. It returns a list so it has the same interface as the NFA version.
- `void setNext({symbols: [(State, [(write, move), ...])]})`: sets the transitions for the given symbols.

### Class `MultiTapeTM`

Variables:
- `sigma`: the input alphabet (default `0`, `1`).
- `q`: the list of `State`s.
- `f`: the names of the final states.
- `tapes`: k tapes. Tape 1 holds the input and the other tapes start blank. Use a **blank symbol** instead of end markers. About 2 blanks on each end is enough to make a tape look infinite.
- `tapeHead`: the head position on each tape.
- `state`: the current state. The original spec (IX) says `tapeHead` "is the current state (or index of state)", so both are kept.

Functions:
- `MultiTapeTM([State], [String], [char])`: constructor taking the states, the final state names and the input symbols. Use `deepcopy` on the inputs. Optional: check that every transition uses valid symbols, and print an error if one doesn't.
- `Boolean deltaHat(String)`: puts the string on tape 1 and runs the machine. Each step reads all heads, follows the transition, then writes and moves on every tape. Returns `True` if the string is accepted, `False` otherwise.

## Defense

1. You'll be given a problem about multitape TMs and must solve it correctly.
2. Encode your answer in the program to show that it's correct.
3. Explain the program in layman's terms.

## Development

Requires [uv](https://docs.astral.sh/uv/).

```sh
uv sync                 # install dev tools
uv run python main.py   # run
uv run ruff check .     # lint
uv run ruff format .    # format
uv run ty check         # type check
uv run pytest           # test
```

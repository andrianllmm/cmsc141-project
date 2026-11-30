# AGENTS.md

CMSC 141 final project: a Multitape Turing Machine (item XII) in Python.

## Spec

- `README.md` (Spec section) is what to build; `INSTRUCTIONS.md` is the original assignment. If they disagree, follow `INSTRUCTIONS.md` and flag the mismatch.
- Use the spec's names and signatures exactly, including its camelCase (`deltaHat`, `setNext`, `tapeHead`).
- Keep the main work (building machines, testing strings) outside the classes. `main.py` is the blank defense template; keep it free of machines. Finished example machines go in `examples/`, one module per machine exposing `build()`.

## Code

The authors must explain this code in plain words at the defense, so optimize for a classmate reading it once.

- Write the simplest code that meets the spec: plain loops, lists, and dicts, standard library only. Add an abstraction only when the spec calls for it.
- Type-annotate every signature and non-obvious attribute. Reuse the aliases in `multitape_tm/state.py`.
- Give every public class and method a Google-style docstring: one line when enough, `Args:` when parameters need explaining.
- Keep comments to one line, explaining why.
- Work test-first: add or update a test in `tests/` before changing behavior.
- Before committing, make lint, format, type check, and tests pass (commands in `README.md`, Development section).

## Git

- Land every change on `main` through a PR; never push to `main`. If on a feature branch, keep working there. If on `main`, create a branch named `<type>/<short-desc>` first.
- Write Conventional Commits (`feat:`, `fix:`, `test:`, `docs:`, `refactor:`, `build:`, `ci:`, `chore:`), one logical change per commit. PR titles follow the same format.

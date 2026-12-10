import runpy

example = runpy.run_path("examples/even-0s-odds-1s.py")
machine = example["build"]()

cases = {
    "": False,
    "0": False,
    "1": True,
    "00": False,
    "11": False,
    "001": True,
    "010": True,
    "100": True,
    "10": False,
    "111": True,
    "0011": False,
}

for word, expected in cases.items():
    actual = machine.deltaHat(word)
    print(f"{word!r}: expected={expected}, actual={actual}")
    assert actual == expected, f"Wrong result for {word!r}"

print("All cases passed!")

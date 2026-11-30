# CMSC 141 Final Project

**Instruction:** Follow the classes listed. Perform the main purpose of your task outside the classes (set-up the FA, accept or reject the string, convert, find the pairs, etc.)

## I. DFA and NFA

### Class: DFA

**Variables:**

- `sigma` − The list of alphabet symbols (default values are 0 and 1)
- `q` − list of State Class
- `f` − list of String (name of final states)

**Functions:**

- `DFA([State], [String], [char])` − The constructor with the list of states as the first parameter, the list of final states as the second parameter, and the third parameter is a list of input symbols. A problem with assigning values could exist, so deepcopy is recommended. This function (*optional*) checks if all the symbols for the transition of the states are correct, it prints an error message if incorrect.
- `Boolean DeltaHat(String)` − It is an extended transition function that returns true if the string is accepted by the DFA and false otherwise.

### Class: State

**Variables:**

- `name` − The name of the state.
- `next` − The row of the transition table for the state (dictionary is recommended if you use Python). The index is the alphabet symbol and the value is the next state (Class State).

**Functions:**

- `State(String)` − The constructor that assigns the name of the state.
- `[State] delta(symbol)` − This returns the next state(s) given the symbol. It returns a list of states so that the NFA and ε− can also use this Class.
- `void setNext([symbol: [State]])` − set the next state(s) of the current state given the symbol.

### Class: NFA

**Variables:** same to DFA

**Functions:** same to DFA

## II. ε−NFA

### Class: ε−NFA

Same to NFA on I with:

- `[State] eclose(State)` − returns the eclose of the state. Note: need to use the eclose of all the next states in every transition.

### Class: State

Same to I with ε in the transition.

## III. ε−NFA to NFA to DFA

### Class: ε−NFA

Same to II:

- w/o deltaHat Function.
- w/ `NFA toNFA(char)` − It returns the NFA (class) converted from this ε−NFA (class).

### Class: NFA

Same to I:

- w/o deltaHat Function.
- w/ `DFA toDFA(char)` − It returns the DFA (class) converted from this NFA (class).

### Class: State

Same to I.

## IV. Table-Filling Algorithm

### Class: ε−NFA

Same to I:

- w/o deltaHat Function.
- w/ `[[char]] tableFilling(show)` − It returns the table of indistinguishable pairs with an option to show the step-by-step process as a parameter.
- w/ `DFA minDFA()` − It returns a minimized DFA (class) based on the table.

### Class: State

Same to I.

## V. Mealy, Moore and Mealy to Moore

### Class: Mealy

Same to DFA on I:

- w/o deltaHat Function.
- w/ `String getOutput(String)` − It returns the output string based on the parameter.
- w/ `Moore toMoore()` − It returns the Moore (class) converted from this Mealy (class).

### State Class

Same to I w/ output in the transition.

### Class: Moore

Same to DFA on I:

- w/o deltaHat Function.
- w/ `String getOutput(String)` − It returns the output string based on the parameter.

### State Class

Same to I w/:

- `output` − the ouput symbol of the state.
- `char getOutput(void)` − It returns the output symbol of the state.

## VI. Deterministic PDA

### Class: DPDA

Same to DFA on I w/:

- `stack` Variable − It acts as a stack with Z0 as the initial value at the top of the stack. It's better (not required) to create a static push and pop if it doesn't exist.
- stack operation on deltaHat Function.

### State Class

Same to I w/ pop and push of stack symbols in the transition.

## VII. Nondeterministic PDA

### Class: NPDA

Same to NFA on I.

### State Class

Same to I w/ pop and push of stack symbols in the transition:

- `stack` Variable − It acts as a stack with Z0 as the initial value at the top of the stack. It's better (not required) to create a static push and pop if it doesn't exist.
- stack operation on delta Function.

## VIII. Linear Bounded Automata

### Class: LBA

Same to DPDA on VI w/:

- `tape` Variable (instead of the stack) − It has two end markers and the input symbol is inside the tape.
- tape operation on deltaHat Function.
- Left and Right end marker, and input string on the tape.

### State Class

Same to I w/ replacement of tape symbols in the transition.

## IX. Deterministic TM

### Class: DTM

Same to LBA on VIII w/:

- Blank symbol instead of end markers. Around two Blank symbols per both ends are enough to make it look like an infinite tape.
- `tapeHead` variable − It is the current state (or index of state).

### State Class

Same to VIII.

## X. Nondeterministic TM

### Class: NTM

Same to DTM on IX.

### Class: State

Same to VII w/:

- `tape` Variable (instead of the stack)
- replacement of tape symbols in the transition

## XI. Multitrack TM

### Class: MultiTrackTM

Same to DTM on IX.

### Class: State

Same to IX w/ multitrack transition function and next variable.

## XII. Multitape TM

### Class: MultiTapeTM

Same to DTM on IX.

### Class: State

Same to IX w/ multitape transition function and next variable.

## Defense

- You will answer the problem related to your task (should be correct).
- Encode your answer in the program (to confirm if your answer is correct).
- Defend your program (explain in layman's terms).

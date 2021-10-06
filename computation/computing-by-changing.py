#!/usr/bin/env python3

X_B = {
    ("B", "s1"): ("(", "R", "s2"),
    ("B", "s2"): ("1", "R", "s2b"),
    ("B", "s2b"): ("1", "R", "s3"),
    ("B", "s3"): ("1", "R", "s4"),
    ("B", "s4"): ("+", "R", "s5"),
    ("B", "s5"): ("1", "R", "s6"),
    ("B", "s6"): ("1", "R", "s7"),
    ("B", "s7"): ("1", "R", "s8"),
    ("B", "s8"): ("1", "R", "s8b"),
    ("B", "s8b"): (")", "R", "s9"),

    ("B", "s9"): ("B", "L", "s9"),
    (")", "s9"): (")", "L", "s9"),
    ("1", "s9"): ("1", "L", "s9"),
    ("+", "s9"): ("1", "R", "s10"),

    ("1", "s10"): ("1", "R", "s10"),
    (")", "s10"): ("B", "L", "s11"),
    ("1", "s11"): (")", "R", "s12"),

    ("B", "s12"): ("B", "R", "s12"),
}

# s1: BB
#     ^
# s2: XB
#      ^
# s3: XB
#     ^
# s4: BB
#      ^

def simulate(instructions):
    tape = ["B"] * 16
    head = 0
    state = "s1"

    for _ in range(24):
        print(state + ": " + "".join(tape))
        print("    " + " " * head + "^")
        key = (tape[head], state)
        tape[head], head_dir, state = instructions[key]
        head += 1 if head_dir == "R" else -1

simulate(X_B)

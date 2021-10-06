#!/usr/bin/env python3

X_B = {
    ("B", "s1"): ("X", "R", "s2"),
    ("B", "s2"): ("B", "L", "s3"),
    ("X", "s3"): ("B", "R", "s4"),
    ("B", "s4"): ("B", "L", "s1"),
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
    tape = ["B", "B"]
    head = 0
    state = "s1"

    for _ in range(12):
        print(state + ": " + "".join(tape))
        print("    " + " " * head + "^")

        key = (tape[head], state)
        tape[head], head_dir, state = instructions[key]
        head += 1 if head_dir == "R" else -1

simulate(X_B)

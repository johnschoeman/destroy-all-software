#!/usr/bin/env python3

i = 0

while i < 3:
    print("start loop:", i)
    for j in range(0,3):
        print("j:", j)
        if j == 2:
            continue
    print("finish loop:", i)
    i += 1

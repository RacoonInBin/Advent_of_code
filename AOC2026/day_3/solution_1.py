#!/usr/bin/python3

with open("input.txt") as f:
    ls = f.read().strip().split("\n")

SQUARE_LEN = len(ls) - 1

square_counter = 0

def check_squares(top_left, len) -> int:
    counter = 0
    if ls[top_left[0]][top_left[1]] != "#":
        return 0

    for i in range(1, len + 1):
        if ((ls[top_left[0]][top_left[1] + i] == "#") and
        ((ls[top_left[0] + i][top_left[1]] == "#")) and
        (ls[top_left[0] + i][top_left[1] + i] == "#")):
            counter += 1

    return counter

for i, _ in enumerate(ls):
    for j, _ in enumerate(ls):
        # large squares
        if i >= j:
            square_counter += check_squares([i, j], SQUARE_LEN - i)
        else:
            square_counter += check_squares([i, j], SQUARE_LEN - j)



print(square_counter)
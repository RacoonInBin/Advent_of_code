#!/usr/bin/python3
import itertools

with open("input.txt") as f:
    ls = f.read().strip().split("\n")

SQUARE_LEN = len(ls) - 1
square_counter = 0

def check__squares(top_left, len) -> int:
    counter = 0
    if ls[top_left[0]][top_left[1]] != "#":
        return 0

    pairs = list(itertools.product(list(range(1, SQUARE_LEN + 1)), repeat = 2))

    for i in pairs:
        right_edge = [top_left[0] + i[0], top_left[1] + i[1]]
        lower_edge = [right_edge[0] + i[1], right_edge[1] - i[0]]
        left_edge = [top_left[0] + i[1], top_left[1] - i[0]]

        if ((right_edge[0] > SQUARE_LEN or right_edge[1] > SQUARE_LEN) or
            (lower_edge[0] > SQUARE_LEN or lower_edge[1] > SQUARE_LEN) or
            (left_edge[0] < 0 or left_edge[1] < 0)):
            continue
        else:
            if ((ls[right_edge[0]][right_edge[1]] == "#") and
                ((ls[lower_edge[0]][lower_edge[1]] == "#")) and
                (ls[left_edge[0]][left_edge[1]] == "#")):
                    counter += 1

    for i in range(1, len + 1):
        if ((ls[top_left[0]][top_left[1] + i] == "#") and
        ((ls[top_left[0] + i][top_left[1]] == "#")) and
        (ls[top_left[0] + i][top_left[1] + i] == "#")):
            counter += 1

    return counter

for i, _ in enumerate(ls):
    for j, _ in enumerate(ls):
        print(f"[i = {i}, j = {j}]")
        if i >= j:
            square_counter += check__squares([i, j], SQUARE_LEN - i)
        else:
            square_counter += check__squares([i, j], SQUARE_LEN - j)

print(square_counter)
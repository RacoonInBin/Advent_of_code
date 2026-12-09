#!/usr/bin/python3

with open("/home/filipmatura/Desktop/AOC_2026/day_3/input.txt") as f:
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

def check_rotated_squares(top_left, len) -> int:
    counter = 0

    if ls[top_left[0]][top_left[1]] != "#":
        return 0

    for i in range(1, len + 1):
        right_edge = [top_left[0] + i, top_left[1] + i]
        lower_edge = [right_edge[0] + i, right_edge[1] - i]
        left_edge = [lower_edge[0] - i, lower_edge[1] - i]

        

        if ((right_edge[0] > SQUARE_LEN or right_edge[1] > SQUARE_LEN) or
            (lower_edge[0] > SQUARE_LEN or lower_edge[1] > SQUARE_LEN) or
            (left_edge[0] > SQUARE_LEN or left_edge[1] > SQUARE_LEN)):
            continue
        else:
            if ((ls[right_edge[0]][right_edge[1]] == "#") and
                ((ls[lower_edge[0]][lower_edge[1]] == "#")) and
                (ls[left_edge[0]][left_edge[1]] == "#")):
                    counter += 1
                    

    for i in range(1, len + 1):
        right = len
        down = SQUARE_LEN - i # tutaj

        if right == down:
            continue
        
        right_edge = [top_left[0] + down, top_left[1] + right]
        lower_edge = [right_edge[0] + right, right_edge[1] - down]
        left_edge = [lower_edge[0] - down, lower_edge[1] - right]

        print(f"-top edge {top_left}, right edge {right_edge}, lower edge {lower_edge}, left edge {left_edge}")

        if ((right_edge[0] > SQUARE_LEN or right_edge[1] > SQUARE_LEN) or
            (lower_edge[0] > SQUARE_LEN or lower_edge[1] > SQUARE_LEN) or
            (left_edge[0] > SQUARE_LEN or left_edge[1] > SQUARE_LEN)):
            continue
        else:
            if ((ls[right_edge[0]][right_edge[1]] == "#") and
                ((ls[lower_edge[0]][lower_edge[1]] == "#")) and
                (ls[left_edge[0]][left_edge[1]] == "#")):
                    counter += 1

    return counter


    


for i, _ in enumerate(ls):
    for j, _ in enumerate(ls):
        # large squares
        if i >= j:
            square_counter += check_squares([i, j], SQUARE_LEN - i)
            square_counter += check_rotated_squares([i, j], SQUARE_LEN - i)
        else:
            square_counter += check_squares([i, j], SQUARE_LEN - j)
            square_counter += check_rotated_squares([i, j], SQUARE_LEN - j)



print(square_counter)
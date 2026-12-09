#!/usr/bin/python3
# same but remove \n from input
import itertools

with open("/home/filipm/Desktop/AOC_2026/day_4/input.txt") as f:
    ls = f.read().strip().split("\n")

new_ls = ""
for i in ls:
    new_ls += i

ls = [new_ls]

instruction_count = 0

instruction_count = 0

for index, i in enumerate(ls):
    barcode_len = len(i)

    instructions = 1

    while True:
        instructions_found = False
        # generate pattern 0 0 0 0 nebo 0 1 0 1 0 1 0 1, 0 1 2 0 1 2, 0 1 2 3
        pattern = [x % instructions for x in range(0, barcode_len)]

        pattern_dict = {}

        # sort characters by pattern to dictionary
        for idx, j in enumerate(pattern):
            if j not in pattern_dict:
                pattern_dict[j] = i[idx]
            else:
                pattern_dict[j] += i[idx]

        fail_found = False
        values_correct = 0
        # sort dictionary so the character not start with "?"
        for x in pattern_dict.values():
            while True:
                if (x == len(x) * "?"):
                    break
                if x[0] == "?":
                    x = x[-1:] + x[:-1]
                else:
                    break

            # check if every string in dictionary have the same character or "?"
            for id, y in enumerate(x):
                if (y != x[0]) and (y != "?"):
                    fail_found = True
                    break

                if ((id + 1) == len(x)):
                    values_correct += 1

            if (fail_found):
                break

            if (values_correct == len(pattern_dict)):
                instructions_found = True
                break

        if (instructions_found):
            break

        instructions += 1
    instruction_count += instructions
    
print(f"instruction count: {instruction_count}")
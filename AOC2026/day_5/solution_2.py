#!/usr/bin/python3
from itertools import product

with open("/home/filipm/Desktop/AOC_2026/day_5/input.txt") as f:
    ls = f.read().strip().replace("[", "").replace("]", "").split(" ")

list_of_buttons = []

for i in range(1, 10):
    list_of_buttons.extend(list(product(ls, repeat = i)))

def divide(dividend: int, divisor: int) -> int:
    # returned value is rounded down
    if divisor == 0:
        raise ZeroDivisionError("Divisor can't be 0")

    return dividend // divisor

def push_value(displayed_value: int, num: int) -> int:
    if displayed_value == 0:
        return num

    x = (displayed_value * 10) + num
    if len(str(x)) > 4:
        return displayed_value
    else:
        return x

def multiply(multiplicand: int, multiplier: int) -> int:
    x = multiplicand * multiplier
    if len(str(x)) > 4:
        return multiplicand
    else:
        return x

def replace_value(displayed_value: int, old_value: int, new_value: int) -> int:
    return_value = ""
    for i in str(displayed_value):
        if (i == str(old_value)):
            return_value += str(new_value)
        else:
            return_value += i
    
    return int(return_value)

def to_octal(displayed_value: int) -> int:
    x = int(oct(displayed_value)[2:])
    if len(str(x)) > 4:
        return displayed_value
    else:
        return x

def remove_rightmost_digit(displayed_value: int) -> int:
    return displayed_value // 10

counter = 0
num_appear = set()

for j in list_of_buttons:
    initial_value = 0

    for i in j:
        if "/" in i:
            initial_value = divide(initial_value, int(i[1:]))
        elif "*" in i:
            initial_value = multiply(initial_value, int(i[1:]))
        elif "->" in i:
            left, right = i.split("->")
            initial_value = replace_value(initial_value, int(left), int(right))
        elif i == "oct":
            initial_value = to_octal(initial_value)
        elif i == "bksp":
            initial_value = remove_rightmost_digit(initial_value)
        elif i.isdigit():
            initial_value = push_value(initial_value, int(i))

        if initial_value == 0:
            break
    
    if initial_value in num_appear:
        continue
    else:
        num_appear.add(initial_value)

    counter += initial_value

print(counter)
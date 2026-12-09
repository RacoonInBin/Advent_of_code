#!/usr/bin/python3
from itertools import cycle

# iterate through list forever
WAYPOINTS = ['o', 'y', 'g', 'b', 'v', 'r']
pool = cycle(WAYPOINTS)
counter = 0

def sort_string(s): 
    return ''.join(sorted(s, key='rvbgyo'.index))


with open("input.txt") as f:
    ls = f.read().strip()

ls = sort_string(ls)

for i in ls:
    
    while True:

        if (next(pool) == i):
            counter += 1
            break
        else:
            counter += 1

print(counter)


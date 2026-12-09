#!/usr/bin/python3

# Most common IDs
TOP_ID_COUNT = 3
id_multi = 1

with open("input.txt") as f:
    ls = f.read().strip().split("\n")

counts = {}

for id in ls:
    if not id in counts:
        counts[id] = 1
    else:
        counts[id] += 1


sorted_counts = sorted(counts.items(), key=lambda x:x[1], reverse = False)

for i in range(TOP_ID_COUNT):
    id_multi *= int(sorted_counts[i][0])

print(id_multi)
from collections import Counter
from math import prod

file = open("day1.txt")
ids = [int(line) for line in file]

counts = Counter(ids)
sorted_ids = sorted(counts, key=counts.get)

result = prod(sorted_ids[-3:])
print(f"Part 1: {result}")

result = prod(sorted_ids[:3])
print(f"Part 2: {result}")

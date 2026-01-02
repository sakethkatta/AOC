from collections import Counter

file = open("day2.txt")
program = file.readline().strip()

colors = "roygbv"
position = 0
instruction = 0
while instruction < len(program):
    position += 1
    if colors[position % 6] == program[instruction]:
        instruction += 1
print(f"Part 1: {position}")

counts = Counter(program)
new_program = ""
for color in "rvbgyo":
    new_program += color * counts[color]

position = 0
instruction = 0
while instruction < len(new_program):
    position += 1
    if colors[position % 6] == new_program[instruction]:
        instruction += 1
print(f"Part 2: {position}")

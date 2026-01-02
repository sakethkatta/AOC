file = open("day3.txt")
grid = [line.strip() for line in file]
size = len(grid)

trees = set()
for row in range(size):
    for col in range(size):
        if grid[row][col] == "#":
            trees.add((row, col))

result = 0
for row, col in trees:
    for side in range(1, size - max(row, col)):
        if (row, col + side) in trees and (row + side, col) in trees and (row + side, col + side) in trees:
            result += 1
print(f"Part 1: {result}")

result = 0
for row, col in trees:
    for right_row, right_col in trees:
        dx = right_col - col
        dy = right_row - row
        if dx > 0 and dy >= 0:
            if (row + dx, col - dy) in trees and (row + dy + dx, col + dx - dy) in trees:
                result += 1
print(f"Part 2: {result}")

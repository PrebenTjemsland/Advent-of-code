trees = set()
count = 0
with open('Dataset.txt') as f:
    for row, line in enumerate(f):
        for col, char in enumerate(line.strip()):
            if char == "#":
                trees.add((row, col))
size = max(max(r, c) for r, c in trees) + 1
for (row, col) in trees:
    for d in range(1, size):
        if (row, col + d) in trees and (row + d, col) in trees and (row + d, col + d) in trees:
            count += 1
print(count)

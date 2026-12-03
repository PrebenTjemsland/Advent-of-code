trees = set()
with open('Dataset.txt') as f:
    for row, line in enumerate(f):
        for col, char in enumerate(line.strip()):
            if char == "#":
                trees.add((row, col))

size = max(max(r, c) for r, c in trees) + 1
count = 0

for (r, c) in trees:
    for a in range(1, size):
        for b in range(0, size):
            # side vector v = (a, b), rotated 90 degrees: w = (-b, a)
            p1 = (r + a, c + b)             # p + v
            p2 = (r - b, c + a)             # p + w
            p3 = (r + a - b, c + b + a)     # p + v + w
            if p1 in trees and p2 in trees and p3 in trees:
                count += 1

print(count)
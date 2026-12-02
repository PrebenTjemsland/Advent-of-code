total_distance = 0
chars = ['r', 'o', 'y', 'g', 'b', 'v']
n = len(chars)

with open('Dataset.txt') as f:
    line = f.readline()
    prev = 0
    print(line)
    for char in line:
        pos = chars.index(char) + 1
        distance = (pos - prev) % n or n
        total_distance += distance
        prev = pos

    print(total_distance-1)



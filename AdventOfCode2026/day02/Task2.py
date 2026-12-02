total_distance = 0
chars = ['r', 'o', 'y', 'g', 'b', 'v']
order = "rvbgyo"
n = len(chars)

with open('Dataset.txt') as f:
    line = f.readline()
    sorted_line = "".join(sorted(line, key=order.index))
    prev = 1
    for char in sorted_line:
        pos = chars.index(char) + 1
        distance = (pos - prev) % n or n
        total_distance += distance
        prev = pos
    print(total_distance)
ids = {}

with open('Dataset.txt') as f:
    while True:
        line = f.readline()
        if not line:
            break
        if int(line) not in ids:
            ids.update({int(line) : 1})
        if int(line) in ids:
            ids.update({int(line): ids.get(int(line))+1})
    sorted = sorted(ids.items(), key=lambda x: x[1] , reverse=True)[:3]
    multiplied=0
    for k, v in sorted:
        if  multiplied == 0:
                multiplied = k
        else:
            multiplied *= k

print("sum: ", multiplied)



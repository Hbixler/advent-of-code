file = open("daythree.txt")

coords = []
rowNum = 0
boxCount = 0

for line in file:
    colNum = 0
    row = []
    line = line.strip()

    for char in line:
        if char == "#":
            row.append(colNum)
        colNum += 1

    matches = []
    for x in range(rowNum - 1, -1, -1):
        toCompare = coords[x]
        matches = [col for col in toCompare if col in row]

        distance = abs(x - rowNum)
        for match in matches:
            if match + distance in matches:
                boxCount += 1

    coords.append(row)
    rowNum += 1

print(boxCount)
file = open("daythree.txt")

coords = []
rowNum = 0
boxCount = 0
maxLength = 0

for line in file:
    colNum = 0
    row = []
    line = line.strip()

    if maxLength == 0:
        maxLength = len(line) - 1

    for char in line:
        if char == "#":
            row.append(colNum)
        colNum += 1
    coords.append(row)

    for col in row:
        for tempMax in range(maxLength, 0, -1):
            for xDist in range(tempMax, 0, -1):
                yDist = tempMax - xDist
                tracker = [rowNum, col]

                # right x, up y
                tracker[0] -= yDist
                tracker[1] += xDist

                if tracker[0] < 0 or tracker[1] not in coords[tracker[0]]:
                    continue

                # up x, left y
                tracker[0] -= xDist
                tracker[1] -= yDist

                if tracker[0] < 0 or tracker[1] not in coords[tracker[0]]:
                    continue

                # left x, down y
                tracker[0] += yDist
                tracker[1] -= xDist

                if tracker[1] not in coords[tracker[0]]:
                    continue
                
                boxCount += 1

    rowNum += 1

print(boxCount)
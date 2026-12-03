import re

file = open("daytwo.txt")

instructions = ""
weights = {
    "r": 0,
    "o": 5,
    "y": 4,
    "g": 3,
    "b": 2,
    "v": 1
}

for line in file:
    instructions += line

def custom_sort(item):
    return weights[item]

instructions = sorted(instructions, key=custom_sort)

#print(instructions)

searchLine = "oygbv" + ("roygbv" * len(instructions))
regex = r""

for char in instructions:
    regex += re.escape(char)
    regex += r"\w*?"

match = re.search(regex, searchLine)

print(match.span()[1])
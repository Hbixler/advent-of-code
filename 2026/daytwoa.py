import re

file = open("daytwo.txt")

instructions = ""

for line in file:
    instructions += line

searchLine = "oygbv" + ("roygbv" * len(instructions))
regex = r""

for char in instructions:
    regex += re.escape(char)
    regex += r"\w*?"

match = re.search(regex, searchLine)

print(match.span()[1])
from collections import Counter

file = open("day-one.txt")

nums = []

for line in file:
    num = int(line.split()[0])
    nums.append(num)

counter = Counter(nums)
top_three = counter.most_common(3)

print(top_three[0][0] * top_three[1][0] * top_three[2][0])

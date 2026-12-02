from collections import Counter

file = open("dayone.txt")

nums = []

for line in file:
    num = int(line.split()[0])
    nums.append(num)

counter = Counter(nums)
top_three = counter.most_common()

print(top_three[-1][0] * top_three[-2][0] * top_three[-3][0])
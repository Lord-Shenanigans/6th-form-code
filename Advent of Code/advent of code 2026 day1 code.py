file = open("advent of code 2026 day1.txt", "r")

data = []

for line in file:
    data.append(int(line.strip()))

# print(len(data))

items  = {}

for x in range(len(data)):
    item = data[x]
    items[item] = 0

for x in range(len(data)):
    item = data[x]
    items[item] += 1

# print(items)

count = 1
while len(items) > 3:
    keys = list(items.keys())
    for i in range(len(keys)):
        key = keys[i]
        itemCount = items[key]
        if itemCount <= count:
            items.pop(key)
    count += 1
# print(items)

answer = 1
answer1 = 0
keys = list(items.keys())
for i in range(len(keys)):
    answer1 = keys[i]
    answer = answer1 * answer

print(answer)
print()

things = {}

for x in range(len(data)):
    thing = data[x]
    things[thing] = 0

for x in range(len(data)):
    thing = data[x]
    things[thing] += 1

# print(things)

count = 10
while len(things) > 3:
    keys = list(things.keys())
    for i in range(len(keys)):
        key = keys[i]
        thingCount = things[key]
        if thingCount >= count:
            things.pop(key)
    count -= 1
# print(items)

answer2 = 1
answer1 = 1

keys = list(things.keys())
for i in range(len(keys)):
    answer1 = keys[i]
    answer2 = answer1 * answer2

print(answer2)

file.close()

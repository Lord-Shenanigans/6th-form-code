file = open("advent of code 2026 day2.txt", "r")

program = []
distance = 0
data = 'null'
waypoints = ['r', 'o', 'y', 'g', 'b', 'v']
pointer = 0

for line in file:
    data = (str(line.strip()))

for i in range(len(data)):
    program.append(data[i])

# print(len(data))
# print(program)

for i in range(len(program)):
    # print(program[i])
    # print(waypoints[pointer])
    # print()
    distanceGained = 0
    if program[i] != waypoints[pointer]:

        while program[i] != waypoints[pointer]:
            if pointer >= len(waypoints) - 1:
                pointer = -1
            pointer += 1
            distance += 1
            distanceGained += 1
            # print(program[i])
            # print(waypoints[pointer])
            # print()
    else:
        distance += 6
        distanceGained += 6
    # print(f"total distance is {distance}")
    # print(f"distance gained is {distanceGained}")

print(f"total distance is {distance}")

print()
items = {}
software = []
pointer  = 0
distance = 0
distanceGained = 0

for x in range(len(waypoints)):
    item = waypoints[x]
    items[item] = 0
# print(items)
# print()
for x in range(len(program)):
    item = program[x]
    items[item] += 1
# print(items)
# print()
for i in range(len(items)):
    value = waypoints[pointer]
    for x in range(items[value]):
        software.append(value)
    if pointer == 0:
        pointer = len(waypoints) - 1
    else:
        pointer -= 1

# print(software)

pointer = 0

for i in range(len(software)):
    # print(software[i])
    # print(waypoints[pointer])
    # print()
    distanceGained = 0
    if software[i] != waypoints[pointer]:

        while software[i] != waypoints[pointer]:
            if pointer >= len(waypoints) - 1:
                pointer = -1
            pointer += 1
            distance += 1
            distanceGained += 1
            # print(software[i])
            # print(waypoints[pointer])
            # print()
    else:
        distance += 6
        distanceGained += 6
    # print(f"total distance is {distance}")
    # print(f"distance gained is {distanceGained}")

print(f"total distance is {distance}")

file.close()

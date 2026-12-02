# 1. Read every ID number from input.txt into a list
all_ids = []

with open("input.txt", "r") as file:
    for line in file:
        clean_line = line.strip()
        if clean_line != "":
            all_ids.append(int(clean_line))

# 2. Count each unique ID and store [count, id] pairs
seen_ids = []
pairs = []

for container_id in all_ids:
    if container_id not in seen_ids:
        seen_ids.append(container_id)
        how_many = all_ids.count(container_id)
        # Put how_many first so Python sorts by frequency!
        pairs.append([how_many, container_id])

# 3. Sort from highest count to lowest count
pairs.sort(reverse=True)

# 4. Part 1: Multiply the 3 MOST common IDs (index 1 is the ID)
part_1 = pairs[0][1] * pairs[1][1] * pairs[2][1]
print("Part 1 Answer:", part_1)

# 5. Part 2: Multiply the 3 LEAST common IDs (the last 3 in the sorted list)
part_2 = pairs[-1][1] * pairs[-2][1] * pairs[-3][1]
print("Part 2 Answer:", part_2)


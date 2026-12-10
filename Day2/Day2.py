COLORS = "roygbv"

# Read the puzzle input from a .txt file
with open("input.txt", "r") as file:
    instructions = file.read().strip()


def step_distance(current_idx, target_idx):
    # Move forward at least 1 step until hitting target_idx
    steps = 1
    pos = (current_idx + 1) % 6
    while pos != target_idx:
        pos = (pos + 1) % 6
        steps += 1
    return steps


# --- PART 1 ---
total_part1 = 0
cur = 0  # Robot starts at 'r' (index 0)

for char in instructions:
    if char in COLORS:
        nxt = COLORS.index(char)
        total_part1 += step_distance(cur, nxt)
        cur = nxt

print("Part 1:", total_part1)


# --- PART 2 ---
# Count how many times each color appears in the instructions
counts = {}
for c in COLORS:
    counts[c] = instructions.count(c)

total_part2 = 0
cur = 0  # Robot starts at 'r' (index 0)
remaining = sum(counts.values())

while remaining > 0:
    best_color = None
    best_dist = -1

    # Greedily pick the available color that gives the largest forward distance
    for c in COLORS:
        if counts[c] > 0:
            dist = step_distance(cur, COLORS.index(c))
            if dist > best_dist:
                best_dist = dist
                best_color = c

    total_part2 += best_dist
    counts[best_color] -= 1
    cur = COLORS.index(best_color)
    remaining -= 1

print("Part 2:", total_part2)


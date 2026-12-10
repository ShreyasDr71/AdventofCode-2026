# Read the grid from input.txt
with open("input.txt", "r") as file:
    lines = [line.strip() for line in file if line.strip()]

rows = len(lines)
cols = len(lines[0])

# Store the (row, col) coordinates of every tree '#' in a set
trees = set()
for r in range(rows):
    for c in range(cols):
        if lines[r][c] == "#":
            trees.add((r, c))


# --- PART 1: Grid-aligned squares ---
part1_count = 0
max_size = min(rows, cols)

for r, c in trees:
    # Try every possible side length 'size' with (r, c) as the top-left corner
    for size in range(1, max_size):
        top_right = (r, c + size)
        bottom_left = (r + size, c)
        bottom_right = (r + size, c + size)

        if top_right in trees and bottom_left in trees and bottom_right in trees:
            part1_count += 1

print("Part 1:", part1_count)


# --- PART 2: All squares (including rotated/tilted) ---
part2_count = 0
tree_list = list(trees)

# Pick every ordered pair of trees (p1, p2) as one directed side of a square
for i in range(len(tree_list)):
    r1, c1 = tree_list[i]
    for j in range(len(tree_list)):
        if i == j:
            continue
        r2, c2 = tree_list[j]

        # Vector from p1 to p2
        dr = r2 - r1
        dc = c2 - c1

        # Rotate vector 90 degrees clockwise to find the other two corners
        p3 = (r2 + dc, c2 - dr)
        p4 = (r1 + dc, c1 - dr)

        if p3 in trees and p4 in trees:
            part2_count += 1

# Every square has 4 directed sides, so each valid square was counted 4 times
print("Part 2:", part2_count // 4)


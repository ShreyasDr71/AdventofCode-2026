# Read all barcode lines from input.txt
with open("input.txt", "r") as file:
    barcodes = [line.strip() for line in file if line.strip()]


def shortest_instruction_length(barcode):
    n = len(barcode)
    # Try every possible pattern length from 1 up to the barcode's full length
    for length in range(1, n + 1):
        valid = True
        # Check each column/position in the repeating pattern
        for offset in range(length):
            # Grab every character that falls on this position of the cycle
            chars = set(barcode[offset::length])
            chars.discard("?")  # '?' can match any color

            # If two different real colors land in the same pattern slot, this length fails
            if len(chars) > 1:
                valid = False
                break

        if valid:
            return length

    return n


# --- PART 1: Sum of shortest instruction lengths for each barcode ---
part1 = 0
for code in barcodes:
    part1 += shortest_instruction_length(code)

print("Part 1:", part1)


# --- PART 2: All barcodes joined together into one continuous barcode ---
combined_barcode = "".join(barcodes)
part2 = shortest_instruction_length(combined_barcode)

print("Part 2:", part2)


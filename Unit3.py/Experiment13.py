# Experiment 13: Blocks World Problem
# Check validity of stacking states

# Store block positions
blocks = {
    "A": "Table",
    "B": "A",
    "C": "Table"
}

# Display block positions
for block, position in blocks.items():
    print(block, "is on", position)

# Check clear blocks
print("\nClear Blocks:")

for block in blocks:
    if block not in blocks.values():
        print(block)

# output:
# A is on Table
# B is on A
# C is on Table

# Clear Blocks:
# B
# C
# Experiment 16: Semantic Network
# Infer new facts using Forward Chaining

# Store knowledge in dictionary
facts = {
    "Dog": ["Animal"],
    "Animal": ["Living Thing"],
    "Cat": ["Animal"]
}

# Display existing facts
print("Existing Facts:")

for key, values in facts.items():
    for value in values:
        print(key, "is a", value)

# Forward chaining
print("\nNew Inferred Facts:")

for key, values in facts.items():
    for value in values:
        if value in facts:
            for new in facts[value]:
                print(key, "is a", new)

# output:
# Existing Facts:
# Dog is a Animal
# Animal is a Living Thing
# Cat is a Animal

# New Inferred Facts:
# Dog is a Living Thing
# Cat is a Living Thing
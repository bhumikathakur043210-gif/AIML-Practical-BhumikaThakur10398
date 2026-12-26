# Experiment 21: Uncertain Reasoning
# Calculate confidence value

# Store confidence values
confidence = [0.8, 0.7, 0.9]

# Calculate average confidence
result = sum(confidence) / len(confidence)

# Display result
print("Confidence Values:", confidence)
print("Average Confidence:", round(result, 2))

# Check confidence level
if result >= 0.7:
    print("High Confidence")
else:
    print("Low Confidence")

    # output:
    # Confidence Values: [0.8, 0.7, 0.9]
# Average Confidence: 0.8
# High Confidence

# Experiment 19: Bayes Theorem
# Calculate posterior probability

# Given probabilities
p_disease = 0.01
p_positive = 0.99
p_false = 0.05

# Apply Bayes theorem
numerator = p_positive * p_disease

denominator = numerator + p_false * (1-p_disease)

# Calculate posterior probability
result = numerator / denominator

# Display result
print("Posterior Probability:", round(result, 4))
print("Percentage:", round(result*100, 2), "%")


# output:
# Posterior Probability: 0.1667
# Percentage: 16.67 %
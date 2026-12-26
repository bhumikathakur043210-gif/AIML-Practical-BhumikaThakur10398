# Experiment 28: Bias-Variance Tradeoff

# Training and validation errors
models = ["Model A", "Model B", "Model C"]
training_error = [28, 8, 1]
validation_error = [30, 10, 25]

# Display errors
for i in range(3):
    print(models[i])
    print("Training Error:", training_error[i], "%")
    print("Validation Error:", validation_error[i], "%")

# Identify model types
print("Model A: Underfitting")
print("Model B: Good Fit")
print("Model C: Overfitting")

# output:
# Model A
# Training Error: 28 %
# Validation Error: 30 %

# Model B
# Training Error: 8 %
# Validation Error: 10 %

# Model C
# Training Error: 1 %
# Validation Error: 25 %

# Model A: Underfitting
# Model B: Good Fit
# Model C: Overfitting
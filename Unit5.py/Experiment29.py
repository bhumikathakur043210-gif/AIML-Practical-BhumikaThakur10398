# Experiment 29: Confusion Matrix

# Given values
TP = 90
TN = 80
FP = 20
FN = 10

# Calculate accuracy
accuracy = (TP + TN) / (TP + TN + FP + FN) * 100

# Display confusion matrix
print("Confusion Matrix")
print("TP:", TP)
print("TN:", TN)
print("FP:", FP)
print("FN:", FN)

print("Accuracy:", accuracy, "%")

# output:
# Confusion Matrix
# TP: 90
# TN: 80
# FP: 20
# FN: 10
# Accuracy: 85.0 %

# Experiment 30: Loan Approval

# Actual and predicted results
actual = ["Yes", "Yes", "No", "No", "Yes"]
predicted = ["Yes", "No", "No", "Yes", "Yes"]

# Calculate TP, TN, FP and FN
TP = TN = FP = FN = 0

for a, p in zip(actual, predicted):
    if a == "Yes" and p == "Yes":
        TP += 1
    elif a == "No" and p == "No":
        TN += 1
    elif a == "No" and p == "Yes":
        FP += 1
    else:
        FN += 1

# Calculate evaluation metrics
precision = TP / (TP + FP)
recall = TP / (TP + FN)
f1 = 2 * precision * recall / (precision + recall)

print("True Positive:", TP)
print("True Negative:", TN)
print("False Positive:", FP)
print("False Negative:", FN)

print("Precision:", round(precision, 2))
print("Recall:", round(recall, 2))
print("F1 Score:", round(f1, 2))


# output:
# True Positive: 2
# True Negative: 1
# False Positive: 1
# False Negative: 1
# Precision: 0.67
# Recall: 0.67
# F1 Score: 0.67
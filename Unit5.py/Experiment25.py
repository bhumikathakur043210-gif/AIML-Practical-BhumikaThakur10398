# Experiment 25: Naive Bayes Classifier

from sklearn.naive_bayes import GaussianNB

# Training data
X = [[20], [25], [30], [35], [40], [45]]
y = ["No", "No", "No", "Yes", "Yes", "Yes"]

# Create and train model
model = GaussianNB()
model.fit(X, y)

# Predict result
age = [[32]]
result = model.predict(age)

print("Age:", age[0][0])
print("Prediction:", result[0])


# output:
# Age: 32
# Prediction: Yes

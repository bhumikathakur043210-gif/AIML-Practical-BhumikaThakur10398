# Experiment 22: Weather Prediction
# Predict weather using humidity and temperature

# Take input from user
humidity = int(input("Enter humidity: "))
temperature = int(input("Enter temperature: "))

# Apply weather rules
if humidity >= 80 and temperature <= 25:
    print("Rainy Weather")

elif humidity >= 70:
    print("Cloudy Weather")

elif temperature >= 30:
    print("Hot Weather")

else:
    print("Normal Weather")

    # output:
#     Enter humidity: 85
# Enter temperature: 22
# Rainy Weather

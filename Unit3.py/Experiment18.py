# Experiment 18: Expert System
# Diagnose car problems using IF-THEN rules

# Take problem from user
problem = input("Enter car problem: ").lower()

# Apply IF-THEN rules
if problem == "battery":
    print("Battery is weak")
    print("Check or replace battery")

elif problem == "engine":
    print("Engine problem detected")
    print("Check engine condition")

elif problem == "tyre":
    print("Tyre problem detected")
    print("Check tyre pressure")

elif problem == "fuel":
    print("Fuel problem detected")
    print("Check fuel level")

else:
    print("Unknown problem")


# output:
# Enter car problem: battery
# Battery is weak
# Check or replace battery
# Experiment 17: Legal Eligibility Checker
# Check voting, driving and employment eligibility

# Take age from user
age = int(input("Enter your age: "))

# Check voting eligibility
if age >= 18:
    print("Eligible for Voting")
else:
    print("Not Eligible for Voting")

# Check basic driving age eligibility
if age >= 18:
    print("Eligible for Driving")
else:
    print("Not Eligible for Driving")

# Check basic employment age condition
if age >= 18:
    print("Eligible for Employment")
else:
    print("Not Eligible for Employment")


# output:
# Enter your age: 20
# Eligible for Voting
# Eligible for Driving
# Eligible for Employment

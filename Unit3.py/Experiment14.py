# Experiment 14: Course Recommendation
# Recommend courses based on student interest

# Store available courses
courses = {
    "ai": "Artificial Intelligence",
    "web": "Web Development",
    "data": "Data Science",
    "java": "Java Programming"
}

# Take student interest
interest = input("Enter your interest: ").lower()

# Recommend course
if interest in courses:
    print("Recommended Course:", courses[interest])
else:

    print("No course available")

    # output:
#   Enter your interest: ai
# Recommended Course: Artificial Intelligence
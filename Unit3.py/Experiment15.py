# Experiment 15: Resolution and Unification
# Check whether two expressions can be unified

# Define unification function
def unify(a, b):

    # Check whether expressions are equal
    if a == b:
        return True

    else:
        return False

# Define facts
fact1 = "Human"
fact2 = "Human"

# Apply unification
if unify(fact1, fact2):
    print("Unification Successful")
    print("Resolution Proved")
else:
    print("Unification Failed")


# output:
# Unification Successful
# Resolution Proved

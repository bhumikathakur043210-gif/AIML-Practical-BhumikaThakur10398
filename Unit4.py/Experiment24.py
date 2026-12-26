# Experiment 24: Alpha-Beta Pruning
# Improve Min-Max search efficiency

# Game tree leaf values
values = [3, 5, 6, 9, 1, 2, 0, -1]

# Alpha Beta function
def alphabeta(depth, index, maximizing,
              values, alpha, beta):

    # Check leaf node
    if depth == 3:
        return values[index]

    if maximizing:
        best = -999

        # Check child nodes
        for i in range(2):
            value = alphabeta(
                depth+1, index*2+i,
                False, values, alpha, beta
            )

            best = max(best, value)
            alpha = max(alpha, best)

            # Prune unnecessary branches
            if beta <= alpha:
                break

        return best

    else:
        best = 999

        # Check child nodes
        for i in range(2):
            value = alphabeta(
                depth+1, index*2+i,
                True, values, alpha, beta
            )

            best = min(best, value)
            beta = min(beta, best)

            # Prune unnecessary branches
            if beta <= alpha:
                break

        return best

# Find best value
result = alphabeta(
    0, 0, True, values, -999, 999
)

# Display result
print("Best Value:", result)

# output:
# Best Value: 5
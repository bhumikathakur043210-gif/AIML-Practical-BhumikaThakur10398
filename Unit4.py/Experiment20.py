# Experiment 20: Bayesian Network
# Burglary and Alarm Problem

# Given probabilities
P_B = 0.01
P_E = 0.02

# Probability of alarm
P_A_BE = 0.95
P_A_BnE = 0.94
P_A_nBE = 0.29
P_A_nBnE = 0.001

# Calculate joint probability
P_BE = P_B * P_E
P_BnE = P_B * (1-P_E)

P_nBE = (1-P_B) * P_E
P_nBnE = (1-P_B) * (1-P_E)

# Calculate probability of alarm
P_A = (P_A_BE * P_BE +
       P_A_BnE * P_BnE +
       P_A_nBE * P_nBE +
       P_A_nBnE * P_nBnE)

# Display results
print("P(Burglary and Earthquake):", P_BE)
print("P(Alarm):", round(P_A, 5))

# output:
# P(Burglary and Earthquake): 0.0002
# P(Alarm): 0.01298

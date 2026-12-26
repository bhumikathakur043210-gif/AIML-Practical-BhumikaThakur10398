# Experiment 26: Data Scaling

import numpy as np

# Original data
data = np.array([10, 20, 30, 40, 50])

# Min-Max Scaling
min_max = (data - min(data)) / (max(data) - min(data))

# Standardization
standard = (data - np.mean(data)) / np.std(data)

print("Original Data:", data)
print("Min-Max Scaling:", min_max)
print("Standardization:", standard)

# output:
# Original Data: [10 20 30 40 50]
# Min-Max Scaling: [0.   0.25 0.5  0.75 1.  ]
# Standardization: [-1.414 -0.707 0. 0.707 1.414]
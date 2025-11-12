from sagittal_brain import run_averages
import numpy as np
import subprocess

# Create input array
data_input = np.zeros((20,20))
data_input[-1,:] = 1

# Expected result
expected = np.zeros(20)
expected[-1] = 1
np.savetxt("brain_sample.csv", data_input, fmt='%d', delimiter=',')

# Run program
subprocess.run(["python","sagittal_brain.py"])

result = np.loadtxt('brain_average.csv`, delimiter=",")
np.testing.assert_array_equal(result, expected)
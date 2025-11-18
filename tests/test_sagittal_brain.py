import numpy as np
import subprocess
import os

def test_sagittal_brain():
    # Create input array
    data_input = np.zeros((20,20))
    data_input[-1,:] = 1

    # Expected result
    expected = np.zeros(20)
    expected[-1] = 1
    np.savetxt("brain_sample.csv", data_input, fmt='%d', delimiter=',')

    # Run program
    subprocess.run(["python","./src/sagittal_average/sagittal_brain.py"])

    result = np.loadtxt("brain_average.csv", delimiter=",")
    np.testing.assert_array_equal(result, expected)

    # Clean up files after running test
    if os.path.exists("brain_sample.csv"):
        os.remove("brain_sample.csv")
    if os.path.exists("brain_average.csv"):
        os.remove("brain_average.csv")
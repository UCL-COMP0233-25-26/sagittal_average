import numpy as np
import os
from src.sagittal.sagittal_brain import run_averages

def test_axis():
    # write new data file
    data_input = np.zeros((20, 20))
    data_input[-1, :] = 1
    np.savetxt("brain_sample.csv", data_input, fmt='%d', delimiter=',')

    # expected output
    expected = np.zeros(20)
    expected[-1] = 1

    # run function
    run_averages(file_input="brain_sample.csv", file_output="brain_average.csv")
    result = np.loadtxt("brain_average.csv",  delimiter=',')

    np.testing.assert_array_equal(result, expected)

    # remove files 
    os.remove("brain_sample.csv")
    os.remove("brain_average.csv")

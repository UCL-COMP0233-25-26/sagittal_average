import numpy as np
import os
from src.sagittal_average.sagittal_brain import run_averages

def test_sagittal_brain():

    input_array = np.array([
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
    ])

    # Save the input array to "input_file.csv"
    np.savetxt("input_file.csv", input_array, delimiter=',', fmt='%.6f')

    # Define the expected output array and save in csv
    expected_array = np.array([[4.0, 5.0, 6.0]])
    np.savetxt("expected_output_file.csv", expected_array, delimiter=',', fmt='%.6f')

    run_averages("input_file.csv", "output_file.csv")

    # Read the result from the output CSV file
    result_array = np.genfromtxt("output_file.csv", delimiter=',')

    # Compare the result with the expected output
    assert np.allclose(result_array, expected_array), f"Test failed: {result_array} != {expected_array}"

    # Clean up the generated files
    os.remove("input_file.csv")
    os.remove("expected_output_file.csv")
    os.remove("output_file.csv")

    print("Test passed.")
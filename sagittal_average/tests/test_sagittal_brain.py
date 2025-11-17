import numpy as np
from ..sagittal_brain import main  

def test_sagittal_average():
    """
    Test Charlene's sagittal brain averaging function with an asymmetric array
    to catch axis errors.
    """

    # --- Step 1: Define input data ---
    data_input = np.array([
        [1, 2, 3, 4, 5],
        [6, 7, 8, 9, 10],
        [11, 12, 13, 14, 15],
        [16, 17, 18, 19, 20],
        [21, 22, 23, 24, 25]
    ])
    
    # --- Step 2: Define expected result ---
    expected_output = np.mean(data_input, axis=0)  # Average per column
    
    # --- Step 3: Save input for Charlene's script ---
    np.savetxt("brain_sample.csv", data_input, fmt='%d', delimiter=',')
    
    # --- Step 4: Run Charlene's script (processes brain_sample.csv → brain_average.csv) ---
    main()  # Assumes main() runs the code; if not, call her processing function directly
    
    # --- Step 5: Load the actual result ---
    actual_output = np.loadtxt("brain_average.csv", delimiter=',')
    
    # --- Step 6: Compare results ---
    assert np.allclose(actual_output, expected_output), (
        f"Expected {expected_output} but got {actual_output}"
    )

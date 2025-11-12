from sagittal_brain import run_averages
import numpy as np

# input = np.array([
#     [0, 0, 0, 0, 0],  
#     [1, 2, 3, 4, 5], 
#     [1, 1, 1, 1, 1], 
#     [2, 2, 2, 2, 2]  
# ])

test_result = run_averages("test_input.csv","test_output.csv")

expected = np.array([0,3,1,2])

print(test_result, expected)
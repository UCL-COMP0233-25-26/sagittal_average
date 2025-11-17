import numpy as np

from sagittal_average.sagittal_brain import calculate_average

def test_calculate_average():
  
 

    test_data = np.array([
        [1, 2, 3],  
        [4, 5, 6]   
    ])
    

    expected_result = np.array([2.0, 5.0])
    
    
    actual_result = calculate_average(test_data)
    

    np.testing.assert_array_equal(actual_result, expected_result)
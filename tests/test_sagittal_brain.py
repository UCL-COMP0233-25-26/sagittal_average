import numpy as np
from pathlib import Path

from sagittal_average.sagittal_brain import run_averages

# 测试文件所在的目录：用来放临时的 csv
TEST_DIR = Path(__file__).parent


def test_run_averages():
    # i. 创建输入数据
    data_input = np.zeros((20, 20), dtype=int)
    data_input[-1, :] = 1

    # ii. 保存到文件（在 tests 目录里，不影响包里的原始 csv）
    input_file = TEST_DIR / "brain_sample.csv"
    np.savetxt(input_file, data_input, fmt="%d", delimiter=",")

    # iii. 期望结果：全 0，最后一个是 1
    expected = np.zeros(20)
    expected[-1] = 1

    # iv. 调用被测函数
    output_file = TEST_DIR / "brain_average.csv"
    run_averages(file_input=str(input_file),
                 file_output=str(output_file))

    # v. 读回结果
    result = np.loadtxt(output_file, delimiter=",")

    # vi. 比较结果是否正确
    np.testing.assert_array_equal(result, expected)

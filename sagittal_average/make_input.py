import numpy as np

# 创建 20x20 的全零矩阵
data_input = np.zeros((20, 20))

# 把最后一行全部改成 1
data_input[-1, :] = 1

# 保存成 brain_sample.csv，覆盖原来的文件
np.savetxt("brain_sample.csv", data_input, fmt='%d', delimiter=',')

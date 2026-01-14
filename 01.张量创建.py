import torch # 需要安装torch模块，虚拟环境中已经安装好了
import numpy as np

# 1. 创建张量标量scalar
data = torch.tensor(10)
print(data)

# 2. numpy 数组，由于data为float64，下面代码也使用该类型
data = np.random.randn(2,3)
data = torch.tensor(data)
print(data)



data  = torch.tensor([[10,20,30], [40, 50, 60]])
print('data--->', data, data.shape)

mydata3 = torch.transpose(data, 0, 1)
print('mydata3--->', mydata3, mydata3.shape)


data1 = torch.randint(0, 10, [1, 2, 3])
data2 = torch.randint(0, 10, [1, 2, 3])
print('data1--->', data1, data1.shape)
print('data2--->', data2, data2.shape)
new_data = torch.cat((data1, data2), dim=0)
print('new_data--->', new_data)
print('new_data.shape--->', new_data.shape)


# 在隐藏层使用tanh函数，在输出层使用sigmoid函数
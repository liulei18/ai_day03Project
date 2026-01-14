1. Pytorch深度学习框架，将数据封装成张量（Tensor）来进行处理。张量就是元素为同一种数据类型的多维矩阵，Pytorch中，张量以类的形式封装起来，对张量的一些运算、处理方法封装在类中
## PyTorch-环境配置
1. 创建虚拟Python环境
* conda create -n DL_Pytorch
* conda create -n DL_pytorch python=3.9
* conda active DL_Pytorch
2. 查看虚拟环境列表
* conda env list
3.激活虚拟环境
* conda activate DL_Pytorch
* conda deactivate
* conda remove -n DL_pytorch --all
4.Pytorch的安装
* pip install torch==1.10.0 -i https://mirrors.cloud.tencent.com/pypi/simple/
import torch
import numpy as np

# torch.arange(start=, end=, step=): 创建指定步长的线性张量  左闭右开
# start: 起始值
# end: 结束值
# step: 步长, 默认1
# torch.linspace(start=, end=, steps=): 创建指定元素个数的线性张量  左闭右闭
# start: 起始值
# end: 结束值
# steps: 元素个数
# step=(end-start)/(steps-1)  value_i=start+step*i
def demo01():
    t1 = torch.arange(0, 10, 2)
    print(f't1: {t1},the type of t1 is {t1.dtype}')
    t2 = torch.linspace(0, 10, 4)
    print(f't2: {t2},the type of t2 is {t2.dtype}')

# torch.rand(size=)/randn(size=): 创建指定形状的随机浮点类型张量
# torch.randint(low=, high=, size=): 创建指定形状指定范围随机整数类型张量  左闭右开
# low: 最小值
# high: 最大值
# size: 形状, 元组

# torch.initial_seed(): 查看随机种子数
# torch.manual_seed(seed=): 设置随机种子数
def demo02():
    t1 = torch.rand(size=(5, 3))    #创建一个5行3列的随机张量，默认类型就是float32
    print(f't1: {t1},the type of tensor is {t1.dtype}, the type of t1 is {type(t1)}')
    torch.manual_seed(19)
    t2 = torch.randint(low=0, high=10, size=(5, 3))
    print(f't2: {t2},the type of tensor is {t2.dtype}, the type of t2 is {type(t2)}')


if __name__ == '__main__':
    #demo01()
    demo02()
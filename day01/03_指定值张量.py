import torch
import numpy as np

# torch.ones(size=): 根据形状创建全1张量
# torch.ones_like(input=): 根据指定张量的形状创建全1张量
def demo01():
    t1 = torch.ones(size=(5,10))
    print(t1)
    a1 = [[1, 2, 3]]
    nt = torch.tensor(a1)
    t2 = torch.ones_like(nt)
    print(t2)

# torch.zeros(size=): 根据形状创建全0张量
# torch.zeros_like(input=): 根据指定张量的形状创建全0张量
def demo02():
    t1 = torch.zeros(size=(5,10))
    print(t1)
    a1 = [[1, 2, 3]]
    nt = torch.tensor(a1)
    t2 = torch.zeros_like(nt)
    print(t2)

# torch.full(size=, fill_value=): 根据形状和指定值创建指定值的张量
# torch.full_like(input=, fill_value=): 根据指定张量形状和指定值创建指定值的张量
def demo03():
    t1 = torch.full(size=(5,10), fill_value=100)
    print(t1)
    a1 = [[1, 2, 3]]
    nt = torch.tensor(a1)
    t2 = torch.full_like(nt, fill_value=100)
    print(t2)


if __name__ == '__main__':
    #demo01()
    #demo02()
    demo03()
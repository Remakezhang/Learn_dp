import torch
import numpy as np
from numpy.ma.core import size


# torch.tensor(data=, dtype=,): 根据指定数据或指定元素类型创建张量
# data: 数据
# dtype: 元素类型
def demo01():
    list1 = [[1., 2, 3], [4, 5, 6]]      #创建的类型是float32,因为有个.
    int1 = 10
    n1 = np.array([[1, 2, 3], [4, 5, 6]])   #这里是为了表明创建张量时，numpy类型也可以作为参数
    t1 = torch.tensor(data=list1)
    print(f't1: {t1}，类型为{t1.dtype}')
    t2 = torch.tensor(data=int1)
    print(f't2: {t2}，类型为{t2.dtype}')
    t3 = torch.tensor(data=n1)
    print(f't3: {t3}，类型为{t3.dtype}')

# torch.Tensor(data=, size=): 根据指定数据或指定形状创建张量
# data: 数据
# size: 形状, 接收元组 (0轴, 1轴, ...) -> 元组有多少个元素就是多少维张量, 对应维度上值就是数据个数
def demo02():
    list1 = [[1., 2, 3], [4, 5, 6]]
    int1 = 10
    n1 = np.array([[1, 2, 3], [4, 5, 6]])
    t1 = torch.Tensor(list1)
    print(f't1: {t1}, 类型为{t1.dtype}')
    #指定形状，这就是tensor()和Tensor()的区别，得到一个2行3列的张量，张量默认类型是float32
    t2 = torch.Tensor(size=(2, 3))
    print(f't2: {t2}，类型为{t2.dtype} ')

# torch.IntTensor(data=)/LongTensor()/FloatTensor()/DoubleTensor(): 创建指定类型的张量
# data: 数据
def demo03():
    #如果元素类型不是制定类型，会自动转换
    t1 = torch.IntTensor([1.0, 2, 3])
    print(f't1: {t1}，类型为{t1.dtype}')
    t2 = torch.LongTensor([1.0, 2, 3])
    print(f't2: {t2}，类型为{t2.dtype}')
if __name__ == '__main__':
    #demo01()
    #demo02()
    demo03()
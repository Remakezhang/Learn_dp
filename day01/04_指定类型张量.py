import torch


# torch.tensor(data=, dtype=):
# dtype: 指定元素类型, 浮点类型默认是float32

# tensor.type(dtype=): 修改张量元素类型
# torch.float32
# torch.FloatTensor
# torch.cuda.FloatTensor

def demo01():
    t1 = torch.tensor(data=[[1.0, 2.0, 3.0], [4.0, 5.0, 6.0]], dtype=torch.float16)
    print(f't1类型为{t1.dtype}')
    t2 = t1.type(torch.float32)
    print(f't2类型为{t2.dtype}')


# tensor.half()/float()/double()/short()/int()/long()
def demo02():
    t1 = torch.tensor(data=[[1.0, 2.0, 3.0], [4.0, 5.0, 6.0]])
    print(f't1类型为{t1.dtype}')
    t2 = t1.half()
    print(f't2类型为{t2.dtype}')
if __name__ == '__main__':
    #demo01()
    demo02()
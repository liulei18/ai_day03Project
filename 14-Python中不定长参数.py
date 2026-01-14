'''

不定长位置参数 => *args
不定长关键词参数 => **kwargs
'''

def func(*args):
    print(args)
    print(type(args))

print(func(1,2,3))

print("-" * 80)
def func2(**kwargs):
    print(kwargs)
    print(type(kwargs))

func2()

func2(name='zhangsan', age=18)

'''
定义函数时不确定参数个数，也不确定传参数类型，可以考虑把*args与**kwargs 一起使用
'''

def func3(*args, **kwargs):
    print(args)
    print(kwargs)

func3(1,2,9, a = 5, b = 5)

print("-" * 80)
'''
*args:不定长位置参数，不仅可以接收普通参数，还可以接收列表，元组等数据容器
**kwargs：不定长关键词参数，不仅可以接收普通的关键词参数，还可以接收字典容器
'''

list1 = [1,2,3,4,5]

dict2 = {
    'a': 18,
    'b': 19
}

func3(*list1, **dict2)
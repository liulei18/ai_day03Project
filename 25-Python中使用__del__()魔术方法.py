'''

其他编程语言不仅有构造函数，还有析构函数
构造函数：类实例化产生对象时触发
析构函数：对象被删除或者销毁时触发
Python中通过__def__()魔术放啊来实现析构函数
'''

class Student(object):
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def eat(self):
        print('i can eat')

    def __del__(self):
        print('对象被删除或者销毁时触发')

s = Student('zhangsan', 20)
print(s.name)
print(s.age)
s.eat() 


# del s
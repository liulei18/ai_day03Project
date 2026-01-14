class Student(object):
    # 1.定义属性
    def __init__(self, name, age):
        self.name = name
        self.age = age

    # 2.定义方法
    def __str__(self):
        return f'我的name是{self.name},今年{self.age}岁了'

s = Student('zhangsan', 20)
print(s)
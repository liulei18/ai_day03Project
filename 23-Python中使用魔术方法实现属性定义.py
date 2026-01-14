'''

属性往往都是通过init魔术方法进行定义的
'''

class Student(object):
    def __init__(self, name, age):
        self.name = name
        self.age = age

s = Student('tom', 20)

print(s.age)
print(s.name)
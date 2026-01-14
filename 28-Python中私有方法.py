'''
class类中通过__修饰的方法就是私有方法
'''

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age


    def eat(self):
        print('i can eat')

    def __func(self):
        print('我是私有方法')

p = Person('ss', 10)
p.eat()
p.__func()
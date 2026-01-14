'''

基本语法
calss 父类(object):
    # 公共属性
    # 公共方法
class 子类（父类）：
    pass

子类对象 = 子类（）
子类对象自动继承父类中的公共属性和公共方法
'''

class Animal(object):
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def eat(self):
        print('i can eat')

    def drink(self):
        print('i can drink')


class Dog(Animal):
    pass

dog = Dog('leo', 18)
print(dog.name)
print(dog.age)
dog.eat()
dog.drink()
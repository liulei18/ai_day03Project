'''

什么是重写？不仅要继承父类中的公共属性和公共方法，子类也要有属于自己的属性和方法，否则继承就失去意义
答：所谓重写，就是子类拥有与父类相同的属性或方法，子类的属性和方法，会自动覆盖父类的属性和方法

父类有一个speak()方法
子类有一个speak()方法
子类会覆盖父类中的speak方法 => 重写机制
'''

class Animal(object):
    # 1. 定义公共属性
    def __init__(self, name, age):
        self.name = name
        self.age = age

    # 2. 定义公共方法
    def sound(self):
        print('i can sound!')


class Dog(Animal):
    # 3. 定义1个重写方法
    def sound(self):
        print('i can wangwangwang!')

class Cat(Animal):
    def sound(self):
        print('i can miao miao miao!')

d = Dog('zs', 20)
d.sound()

c = Cat('lisi', 20)
c.sound()

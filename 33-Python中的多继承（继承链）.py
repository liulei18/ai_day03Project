'''
如果子类同时继承了多个父类，父类中拥有相同的属性或方法，会报错吗？
'''

class Father(object):
    def func(self):
        print('我是 father类中的func方法')

class Mother(object):
    def func(self):
        print('我是 moter类中的func方法')

class Child(Father, Mother):
    pass

child = Child()
child.func()
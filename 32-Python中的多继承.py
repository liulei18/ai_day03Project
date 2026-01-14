'''
Java只支持单继承，Python支持多继承
1个类可以继承多个父类
'''

class Father(object):
    def func1(self):
        print('我是 father 类中的func1方法')

class Mother(object):
    def func2(self):
        print('我是 mother 类中的func2方法')

class Child(Father, Mother):
    pass

child = Child()
child.func1()
child.func2()

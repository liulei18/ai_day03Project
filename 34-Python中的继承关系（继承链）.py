'''
好奇：多继承中，到底继承谁的问题？
答：在Python中，有一个魔术方法mro(),可以表示类与类之间的继承关系
'''

class Father(object):
    def func(self):
        print('我是 father类中的func方法')

class Mother(object):
    def func(self):
        print('我是 moter类中的func方法')

class Child(Father, Mother):
    pass


print(Child.mro())

# 结论：在实际工作中，如果不亲出类与类的继承关系，可以使用子类.mro() 来查看类与类的继承关系
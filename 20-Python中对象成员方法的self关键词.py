class Student(object):
    def eat(self):
        print(self)


s = Student()
print(s)
print(s.eat())

# 结论：self关键词指向实例化对象（谁实例化了这个类，则成员方法中的self执行谁）



'''

Python中只有公有属性和私有属性
通过init魔术方法定义或者对象.属性定义的都是共有属性
在类的内部通过__修饰的属性，如self.__属性就是私有属性，私有属性只能在类内部使用，无法在类外部使用
'''

class Girl(object):
    def __init__(self, name):
        self.name = name
        self.__age = 18

    # 封装专门用于设置或者获取私有属性的方法
    def get_age(self):
        # 可以针对用户请求添加一些限制
        return self.__age

girl = Girl('zs')
print(girl.name)
# print(girl.__age)
print(girl.get_age())
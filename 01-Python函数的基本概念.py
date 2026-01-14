
'''
函数的定义
def 函数名称（参数）：
    函数体
    return 返回值
'''
def greet():
      print("Hello World")

greet()


'''
其他编程语言中，return只能返回一个结果，但是Python比较特殊，可以返回多个结果
'''
def func():
    return 1,2,3

print(func())

print(type(func()))

print('-' * 80)

import random
def generate_code() :
    str = '123467abcdefghijk'
    code = ''
    for i in range(0, 4):
        index = random.randint(0, len(str)-1)
        code += str[index]
           
    return code

print(generate_code())
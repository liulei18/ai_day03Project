'''

global关键字作用
'''

num = 10

def func():
    # 默认情况下：函数内部的变量只能影响函数内部的区域，无法影响全局
    # 声明全局变量，从此以后，num就相当于全局中的num
    global num
    num = 100


func()
print(num) # 10  
'''
什么情况下使用lamda表达式
一个函数本身结构比较简单，一行代码就可以表达清楚，只有一个返回值

基本语法
lambda 函数参数：函数返回值
'''

#定义一个匿名函数，返回一个结果
func2 = lambda :100
#找到内存地址并执行
print(func2())


print("-" * 80)


#普通参数
func3 = lambda a,b: a+b
print(func3(1,2))

#默认值参数
func4=lambda a,b, c = 30: a+b+c
print(func4(1,2))

#不定长位置参数
func5=lambda *args : args
print(func5())

#不定长关键词参数
func6=lambda **kwargs : kwargs
dict1 = {
    'a':1,
    'b':2
}
print(func6(**dict1))

print(func6(a=3,b=4))


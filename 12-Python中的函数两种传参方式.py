'''
1.位置参数
2.关键词参数
'''

def func(name, age, address):
    print(name, age, address)

func('zhangsan', 18, 'chaoyang')

func(age=18, name='zhangsan', address='Chaoyang')
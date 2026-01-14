'''
call魔术方法：当对象被调用时，对象+（）会自动触发
'''
class Adder:
    def __init__(self, value = 0):
        self.data = value

    def __call__(self, x):
        self.data += x

a = Adder()
print(a(1))
print(a(2))
print(a(3))

print(a.data)
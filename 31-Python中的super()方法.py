'''

问题： 在重写下，是否可以让子类调用父类的方法呢？
答：可以，但是需要使用super()方法
'''
from narwhals import Object


# 定义1个父类（汽车）
class Car(Object):
    # 2. 定义公共属性
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    # 3. 定义公共方法
    def run(self):
        print('i can run!')

# 4. 定义汽油车
class GosolineCar(Car):
    # 5. 重写父类run方法
    def run(self):
        print('i can run with gosoline!!')

# 6. 定义电动车
class ElectricCar(Car):
    # 7. 重写 init 魔术方法
    def __init__(self, brand, model, battery):
        # 重用父类 init 中的公共属性
        super().__init__(brand, model)
        # 子类自己的属性
        self.battery = battery
    def run(self):
        print('i can run with electric!')

# 9. 实例化对象
tesla = ElectricCar('tesla', 'modelY', '72')
print(tesla.brand)
print(tesla.model)
print(tesla.battery)

tesla.run()

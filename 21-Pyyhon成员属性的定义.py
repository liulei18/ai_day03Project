class Student(object):
    def get_arr(self):
        print(self.name, self.age)

s = Student()
s.name = 'zhagnsan'
s.age = 20

s.get_arr()

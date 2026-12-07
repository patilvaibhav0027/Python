class Student:
    def __init__(self, name):
        self.name = name

    @staticmethod
    def sayHi():
        print("Hello")

    def __del__():
        pass

s1 = Student("Krishna")
s1.sayHi()

# Student.sayHi()

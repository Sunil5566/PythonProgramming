class User:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def show_detail(self):
        print("Name: ", self.name)
        print("Age: ", self.age)

class Student(User):
    pass            

student1 = Student("Sunil", 24)
student1.show_detail()
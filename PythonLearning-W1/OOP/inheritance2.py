class Employee:
    def __init__(self,name,salary):
        self.name = name
        self.salary = salary

    def show_details(self):
        print("Name: ",self.name)
        print("Salary: ", self.salary)

class Developer(Employee):

    def __init__(self, name, salary, programming_language):
        self.name = name
        self.salary = salary
        self.programming_languae = self.programming_languae


    def write_code(self):
        print("Name: ", self.name)
        print("Salary: ", self.salary)
        print("Programming_Language: ", self.programming_languae)
        print(code = input("Enter text: "))
        




"""
Employee Details:
Name: Sunil
Salary: 50000

Developer Details:
Name: Sunil
Salary: 50000
Programming Language: Python
Sunil is writing Python code.

Designer Details:
Name: Ram
Salary: 45000
Design Tool: Figma
Ram is creating designs using Figma.

"""


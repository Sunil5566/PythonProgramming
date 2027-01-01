class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def show_details(self):
        print("Name:", self.name)
        print("Salary:", self.salary)


class Developer(Employee):

    def __init__(self, name, salary, programming_language):
        super().__init__(name, salary)
        self.programming_language = programming_language

    def write_code(self):
        print("\nDeveloper Details:")
        print("Name:", self.name)
        print("Salary:", self.salary)
        print("Programming Language:", self.programming_language)
        print(f"{self.name} is writing {self.programming_language} code.")


class Designer(Employee):

    def __init__(self, name, salary, design_tool):
        super().__init__(name, salary)
        self.design_tool = design_tool

    def create_design(self):
        print("\nDesigner Details:")
        print("Name:", self.name)
        print("Salary:", self.salary)
        print("Design Tool:", self.design_tool)
        print(f"{self.name} is creating designs using {self.design_tool}.")


# Employee Object
employee = Employee("Sunil", 50000)

print("Employee Details:")
employee.show_details()


# Developer Object
developer = Developer("Sunil", 50000, "Python")
developer.write_code()


# Designer Object
designer = Designer("Ram", 45000, "Figma")
designer.create_design()
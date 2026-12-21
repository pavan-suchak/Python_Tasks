# 7. super()Create Employee → Developer → SeniorDeveloper and use super() to initialize parent attributes.

class Employee:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display_employee(self):
        print("Employee Name: ", self.name)
        print("Employee Age: ", self.age)

class Developer(Employee):

    def __init__(self, name, age, salary):
        super().__init__(name, age)
        self.salary = salary

    def display_developer(self):

        super().display_employee()
        print("Salary: ", self.salary)

class SeniorDeveloper(Developer):
    
    def __init__(self, name, age, salary, role):
        super().__init__(name, age, salary)
        self.role = role

    def display_senior_developer(self):
        super().display_developer()
        print("Role: ", self.role)

s1 = SeniorDeveloper("Abc", 30, 50000, "Backend Developer")
s1.display_senior_developer()
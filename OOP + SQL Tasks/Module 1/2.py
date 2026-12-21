# 2. init ConstructorCreate an Employee class with name, salary, and department. Initialize them using init().

class Employee:

    def __init__(self, name, salary, department):
        self.name = name
        self.salary = salary
        self.department = department

    def display_employee(self):
        print("---------------------")
        print("Employee Name: ", self.name)
        print("Employee Salary: ", self.salary)
        print("Employee Department: ", self.department)

e1 = Employee("Abc", 25000, "IT")
e2 = Employee("Cde", 30000, "Marketing")
e3 = Employee("Xyz", 50000, "HR")

e1.display_employee()
e2.display_employee()
e3.display_employee()
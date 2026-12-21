# 3. Instance vs Class VariablesAdd a class variable company_name to Employee. Create multiple employees and demonstrate the differencebetween instance and class variables.

class Employee:

    company_name = "Abc Company"

    def __init__(self, name, salary, department):
        self.name = name
        self.salary = salary
        self.department = department

    def display_employee(self):
        print("----------------------------")
        print("Employee Name: ", self.name)
        print("Employee Salary: ", self.salary)
        print("Employee Department: ", self.department)
        print("Company Name: ", self.company_name)

print("Before Changing Class Variable Value")

e1 = Employee("Abc", 25000, "IT")
e2 = Employee("Cde", 30000, "Finance")
e3 = Employee("Def", 35000, "HR")

e1.display_employee()
e2.display_employee()
e3.display_employee()

print("----------------------------")
print("After Changing Class Variable Value")

Employee.company_name = "Xyz Company"

e4 = Employee("A", 30000, "Mechanical")
e5 = Employee("B", 40000, "IT")
e6 = Employee("C", 50000, "Finance")

e4.display_employee()
e5.display_employee()
e6.display_employee()
# 4. Instance, Class & Static MethodsAdd display_info() as an instance method, change_company() as a class method, and is_valid_salary() as a staticmethod to Employee.

class Employee:

    company_name = "Abc Company"

    def __init__(self, name, salary, department):
        self.name = name
        self.salary = salary
        self.department = department
        
    def display_employee(self):
        print("-------------------------------")
        print("Employee Name: ", self.name)
        print("Employee Salary: ", self.salary)
        print("Employee Department: ", self.department)
        print("Company Name: ", self.company_name)

    @classmethod
    def change_company(cls, new_company_name):
        cls.company_name = new_company_name

    @staticmethod
    def is_valid_salary(salary):
        return salary > 0

e1 = Employee("Abc", 25000, "Finance")
e2 = Employee("Cde", 30000, "HR")

print("-------------------------------")
print("Instance Method Calling")

e1.display_employee()
e2.display_employee()

print("-------------------------------")
print("Class Method Calling")

Employee.change_company("Xyz Company")

e1.display_employee()
e2.display_employee()

print("-------------------------------")
print("Static Method Calling")
print("-------------------------------")
print(Employee.is_valid_salary(25000))
print(Employee.is_valid_salary(30000))
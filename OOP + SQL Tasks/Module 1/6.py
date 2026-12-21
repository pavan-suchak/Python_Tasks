# 6. InheritanceCreate Person as a parent class with Student and Teacher child classes. Give Person common attributes and let eachchild have its own method.

class Person:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display_person(self):
        print("Name is: ", self.name)
        print("Age is: ", self.age)

class Student(Person):

    def __init__(self, name, age, course):
        super().__init__(name, age)
        self.course = course

    def study(self):
        print(self.name, "is currently studying", self.course)

class Teacher(Person):

    def __init__(self, name, age, subject):
        super().__init__(name, age)
        self.subject = subject

    def teaching(self):
        print(self.name, "is teaching", self.subject)

student1 = Student("Abc", 20, "Maths")
teacher1 = Teacher("Xyz", 30, "Physics")

print("--------------------------------")
print("Student Details")
print("--------------------------------")

student1.display_person()
student1.study()

print("--------------------------------")
print("Teacher Details")
print("--------------------------------")

teacher1.display_person()
teacher1.teaching()
print("\n")
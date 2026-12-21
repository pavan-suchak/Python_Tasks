# 1. Classes & ObjectsCreate a Student class with name, age, and course. Create 3 objects and display their information.

class Student:

    def display_student(self):
        print("Student Name: ",self.name)
        print("Student Age: ", self.age)
        print("Student Roll No: ", self.roll_no)


s1 = Student()
s2 = Student()
s3 = Student()

s1.name = "Abc"
s1.age = 12
s1.roll_no = 10

s2.name = "Cde"
s2.age = 13
s2.roll_no = 11

s3.name = "Xyz"
s3.age = 14
s3.roll_no = 12

s1.display_student()
print("-----------------")
s2.display_student()
print("-----------------")
s3.display_student()
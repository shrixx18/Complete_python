# class variable = Shared among all instances of a class
#                  Defined  outside the constructor
#                  Allow you to share data among all objects created from that class
class Student:

    class_year = 2024
    num_stu = 0

    def __init__(self, name, age):
        self.name = name
        self.age = age
        Student.num_stu += 1


st1 = Student("Heroine", 14)
st2 = Student("Ganja", 15)
st3 = Student("Sticker", 15)
st4 = Student("Boomer", 15)

print(type(st1))
# print(Student.num_stu)
# print(st1.class_year)
# print(st2.class_year)

# print(f"Ny graduating class of {Student.class_year} has {Student.num_stu}")

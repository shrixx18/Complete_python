# class methods = Allow operations related to the class itself
#                   Take cls as the first parameter, which represents the class itself

class Student:
    count = 0
    total_gpa = 0

    def __init__(self, name, gpa):
        self.name = name
        self.gpa = gpa
        Student.count += 1
        Student.total_gpa += gpa

    # INSTANCE METHOD
    def get_info(self):
        return f"{self.name} GPA -> {self.gpa}"

    @classmethod
    def get_count(cls):
        return f"Total # of students: {cls.count}"

    @classmethod
    def get_avg(cls):
        if cls.count == 0:
            return 0
        else:
            return f"{cls.total_gpa / cls.count}"


st1 = Student("Brook", 5)
st2 = Student("Baba", 4)
print(Student.get_count())
print(Student.get_avg())

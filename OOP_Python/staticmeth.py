# static method that belong to a class rather than any object from that class
#       Usually used for general utility functions
# instance methods = best for operations on instances of the class
# static methods = best for utility functions that do not need access to class data


class Employee:
    def __init__(self, name, pos):
        self.name = name
        self.pos = pos

    def get_info(self):
        return f"{self.name} - {self.pos}"

    @staticmethod
    def is_validpos(pos):
        valid_pos = ["Manager", "cashier", "Janitor", "cook"]
        return pos in valid_pos


emp1 = Employee("Nippa", "Manager")
emp2 = Employee("Steward", "Janitor")
print(Employee.is_validpos("cashier"))

print(emp1.get_info())

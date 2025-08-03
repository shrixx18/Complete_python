# nested class
# A class defined another class

class Company:
    class Employee:
        def __init__(self, name, pos):
            self.name = name
            self.pos = pos

        def get_details(self):
            return f"{self.name} - {self.pos}"

    def __init__(self, cname):
        self.cname = cname
        self.employees = []

    def add_empl(self, name, pos):
        new_emp = self.Employee(name, pos)
        self.employees.append(new_emp)

    def list_employees(self):
        return [employee.get_details() for employee in self.employees]


company1 = Company("New Honky Firm Nevada")
company1.add_empl("Dobi Tesla", "Toilet Cleaner")
company1.add_empl("Breaty cool", "Hooter")
company1.add_empl("Vegas air", "Sex Worker")

for employee in company1.list_employees():
    print(employee)

class Employee:
    def __init__(self):   # constructor
        self.emp_id = 101
        self.name = "John"
        self.salary = 50000

    def show(self):
        print("+-----------+----------------+----------------------+")
        print("| Emp ID    | Name           | Salary           |")
        print("+-----------+----------------+----------------------+")
        print("|", self.emp_id, " "*(9-len(str(self.emp_id))), 
              "|", self.name, " "*(14-len(self.name)), 
              "|", self.salary, " "*(9-len(str(self.salary))), "|")
        print("+-----------+----------------+----------------------+")

    def annual_salary(self):
        print("Annual Salary =", self.salary * 12)

    def bonus(self):
        return self.salary * 0.10


e = Employee()
e.show()
e.annual_salary()
print("Bonus =", e.bonus())

e1 = Employee()
e1.show()
e1.annual_salary()
print("Bonus =", e1.bonus())
class Employee:
    def __init__(self,employeeId,name,salary):
        self.employeeId = employeeId
        self.name = name
        self.salary = salary

    def display(self):
        print("Employee Id:",self.employeeId)
        print("Employee name:",self.name)
        print("Salary:",self.salary)

employee1 = Employee(101,'Shiv',55000)
employee1.display()
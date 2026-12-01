from datetime import datetime,date


class Student:
    def __init__(self,name,marks,admission_date):
        self.name = name
        self.__marks = marks
        self.admission_date = admission_date

    def get_marks(self):
        return self.__marks
    def set_marks(self,marks):
        if marks>0 and marks<=100:
            self.__marks = marks
        else:
            raise ValueError ("Marks must be between 0 to 100")

    def display(self):
        print("Student details")
        print("Name:",self.name)
        print("Marks:",self.__marks)
        print("Admission date:",self.admission_date)
        print("Grade:",self.calculate_grade)

name = input("Enter name: ")
# marks = int(input("Enter marks: "))
try: 

    marks = int(input("Enter marks: "))
    if marks < 0 or marks >  100:
        raise ValueError("Marks must be between 0 and 100")
    
except ValueError as e:

    print("Invalid marks",e)

    def calculate_grade(self):
        if self.__marks >= 90:
            return "A"
        elif self.__marks >= 75:
            return "B"
        elif self.__marks >= 60:
            return "C"
        elif self.__marks >= 40:
            return "D"
        else:
            return "Fail"

date_str = input("Enter admission date(DD-MM-YYYY):")

admission_date = datetime.strptime(date_str,"%d-%m-%Y").date() #extracts only date
                        #strptime() converts string into date object

if admission_date<= date.today():
    s1 = Student(name,marks,admission_date)
    s1.display()
else:
    print("Admission date cannot be in future")
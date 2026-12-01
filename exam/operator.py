class Student:
    def __init__(self,marks):
        self.marks = marks
    def __add__(self,other):
        return self.marks + other.marks
s1 = Student(20)
s2 = Student(25)
print(s1+s2)    #internally calls s1.__add__(s2)

class InvalidMarksError(Exception):
    pass

def check_marks(marks):
    if marks < 0 or marks > 100:
        raise InvalidMarksError("Marks must be 0 to 100")

try:
    check_marks(120)
except InvalidMarksError as e:
    print(e)
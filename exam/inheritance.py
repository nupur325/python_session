class Person:
    def __init__(self,name):
        self.name = name
    def display(self):
        print(self.name)

class Student(Person):
    def __init__(self,name,marks):
        super().__init__(name)
        self.marks = marks
    def show(self):
        self.display()
        print(self.marks)
s1 = Student("Shiv",85)
s1.show()

# class Person:
#     def __init__(self, name):
#         self.name = name

#     def display(self):
#         print(self.name)


# class Student(Person):
#     def __init__(self, name, marks):
#         super().__init__(name)
#         self.marks = marks

#     def show(self):
#         self.display()
#         print(self.marks)


# s = Student("Nupur", 90)
# s.show()
def calculate_grade(self):
    if self.__marks >= 90:
        return "A"
    elif self.__marks >= 75:
        return "B"
    elif self.__marks >= 40:
        return "Pass"
    else:
        return "Fail"
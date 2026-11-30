#class creation
class BankAccount:
    #Q1. Constructor
    def __init__(self,acc_no,name,balance):
        self.acc_no = acc_no
        self.name = name
        self.balance = balance

    #Q2. display method
    def display(self):
        print("Account no.:",self.acc_no)
        print("Name:",self.name)
        print("Balance:",self.balance)

#object creation
account1 = BankAccount(1001,'Nupur',5000)
#method calling...display details
account1.display()


class BankAccount:
    def __init__(self,balance):
        self.__balance = balance

    def get_balance(self):
        return self.__balance

    def deposit(self,amount):
        if amount >0:
           self.__balance += amount
        else:
            raise ValueError ("Amount cannot be negative") 

    def withdraw(self,amount):
        if amount < 0:
            raise ValueError ("Amount cannot be negative")
        elif amount > self.__balance:
            print("Insufficient balance")
        else:
            self.__balance -= amount

account = BankAccount(5000)
print(account.get_balance())
account.withdraw(5500)
account.deposit(500)
print(account.get_balance())
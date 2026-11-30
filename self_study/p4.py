class Account:
    def __init__(self, accno, balance):
        self.accno = accno
        self.__balance=balance

    def deposit (self, amount):
        if amount <= 0:
            raise ValueError("deposit must be positive")
        self.__balance += amount

    def withdraw(self, amount):
        if (amount > self.__balance):
            raise ValueError
        balance = self.get_balance() #assigning pvt vaariable value to new variable
        balance -= amount 
        self.set_balance(balance)  #method calling in a class 

    def get_balance(self): #getter used for reading the balance by the system
        return self.__balance  

    def set_balance(self, balance): #setter doesnt return value (it doesnt return any value it updates)
        self.__balance = balance


# a1 = Account(101, 1000)
# a1.deposit(500)
# print(a1.get_balance())

# a1.withdraw(200)
# print(a1.get_balance())

Account(101, 1000)
class Account:
    def __init__(self, owner, balance):
        self.owner = owner
        self.__balance = balance      # private

a = Account("Priya", 5000)
print(a.owner)                        # Priya
# print(a.__balance)        # AttributeError: 'Account' object has no attribute '__balance'
print(a._Account__balance)            # 5000  works (the mangled name)
print(a.__dict__)                     # {'owner': 'Priya', '_Account__balance': 5000}                   

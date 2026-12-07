class Product:
    store = "ShopEasy"                       # class variable (shared)

    def __init__(self, name, price, stock):  # constructor
        self.name = name                     # instance variables
        self.price = price
        self.stock = stock

    def display(self):                       # method
        print(f"{self.name}: Rs.{self.price} ({self.stock} in stock)")

    def apply_discount(self, percent):
        self.price = self.price - self.price * percent / 100

    def sell(self, qty):
        if qty <= self.stock:
            self.stock -= qty
            return True
        return False

p1 = Product("Headphones", 2000, 10)         # objects
p2 = Product("Keyboard", 1500, 5)

p1.display()                                 # method call
p1.apply_discount(10)
p1.sell(2)
print(p1.price)                              # 1800.0  (access attribute outside)


p2.stock = 8                                 # modify attribute outside
p2.display()    
print(Product.store, p1.store)               # ShopEasy ShopEasy


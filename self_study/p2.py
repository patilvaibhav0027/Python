class Movie:
    #variable accessed by all
    theatre = "PVR Pune"  
    total_booked = 0

    def __init__(self, title, price, seats_left): #constructor
        self.title=title
        self.price=price
        self.seats_left = seats_left
        self.revenue = 0

    def display(self):
        print(f"{self.title} | Rs.{self.price} | {self.seats_left} ")

    def book(self, n ): #n is no. of tickets booked

        if self.seats_left == 0:
            print(f"{self.title} is housefull")

        elif self.seats_left < n:
            print(f"{self.seats_left} seats left for {self.title}")
        else: 
            self.seats_left -= n
            self.revenue += n * self.price
            Movie.total_booked += n
            print(f"{n} tickets booked for {self.title}")

    def get_revenue(self):# method that returns a value
        return self.revenue

    def sayHello(self):
        sayHello()

def sayHello():#function out side the class
    print("this hello")

m1=Movie("Leo", 200, 5)
m2 = Movie("Jawan", 250, 3)

m1.sayHello() #defining function out side the class

m1.display()
m2.display()

m1.book(2)
m1.book(4)
m2.book(3)
m2.book(1)

print(m1.title)

m1.price=560
print(m1.price)


m1.screen = "screen A - 1st floor"
print(m1.screen)

print(Movie.theatre)
print(Movie.total_booked)
print(m1.get_revenue())
print(m2.get_revenue())

m2.theatre = "INOX"
print(m1.theatre, m2.theatre)
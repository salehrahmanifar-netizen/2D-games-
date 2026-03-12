
class car():
    def __init__(self):
        self.age = "10"
        self.name = "TRMAP"
        self.color = "Yellow"

    def whoami(self):
        print("HI! My name is " + (my_car.name))
        print("I am " + (my_car.age)+ " years old")
        print("My color is " + (my_car.color))

my_car = car()
my_car.whoami()

my_car.age = "2"
my_car.name = "JAMES"
my_car.color = "Blue"
my_car_2 = car()

print ("""""""""
""")

my_car_2.whoami()


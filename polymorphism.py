class Car:
    def __init__(self , brand , model , price):
        self.brand = brand
        self.model = model
        self.__price = price
    def move(self):
        print("Drive!")

class Scooty:
    def __init__(self , brand , model):
        self.brand = brand
        self.model = model
    def move(self):
        print("Run!")


s1 = Scooty("Jupiter" , "Classic")
c1 = Car("Hundayi" , "Desire" , 1200000)       

c1.move()
s1.move()
print(c1.__price)
                


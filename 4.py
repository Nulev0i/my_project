class Transport:
    def __init__(self, brand, speed):
        self.brand = brand
        self.speed = speed

    def move(self):
        print(f"Transport is moving at {self.speed} km/h")

    def __str__(self):
        return f"Transport: {self.brand}, Speed: {self.speed}"


class Car(Transport):
    def __init__(self, brand, speed, seats):
        super().__init__(brand, speed)   # вызываем конструктор родителя
        self.seats = seats

    def honk(self):
        print("Beep beep!")

    def move(self):                      # переопределяем метод родителя
        print(f"Car {self.brand} is driving at {self.speed} km/h")

    def __str__(self):
        return super().__str__() + f", Seats: {self.seats}"


    def __len__(self):
        return self.seats              # len(car) вернёт количество мест

    def __eq__(self, other):
        if isinstance(other, Car):
            return self.speed == other.speed
        return NotImplemented          # «не умею сравнивать с таким типом»

    def __add__(self, other):
        if isinstance(other, Car):
            return self.speed + other.speed
        return NotImplemented

class Bike(Transport):
    def __init__(self, brand, speed, bike_type):
        super().__init__(brand, speed)
        self.type = bike_type

    def move(self):
        print(f"Bike {self.brand} is cycling at {self.speed} km/h")

    def __str__(self):
        return super().__str__() + f", Type: {self.type}"




t = Transport("Generic", 50)
car1 = Car("Toyota", 180, 5)
car2 = Car("BMW", 220, 4)
bike = Bike("Giant", 30, "mountain")

print(t)
print(car1)
print(bike)

t.move()
car1.move()
bike.move()
car1.honk()

print(len(car1))
print(car1 == car2)
print(car1 + car2)
try:
    print(car1 + bike)
except TypeError as e:
    print(f"TypeError: {e}")

vehicles = [Transport("Generic", 50), Car("Toyota", 180, 5), Bike("Giant", 30, "mountain")]

for v in vehicles:
    v.move()

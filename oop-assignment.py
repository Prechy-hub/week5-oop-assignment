# -------------------------------
# Assignment 1: Design Your Own Class
# -------------------------------

class Superhero:
    def __init__(self, name, power, city):
        self.name = name
        self.power = power
        self.city = city

    def introduce(self):
        return f"I am {self.name}, my power is {self.power}, and I protect {self.city}!"

    def use_power(self):
        return f"{self.name} uses {self.power}!"


# Inheritance Example (Encapsulation + Polymorphism)
class FlyingSuperhero(Superhero):
    def __init__(self, name, power, city, flying_speed):
        super().__init__(name, power, city)
        self.flying_speed = flying_speed

    def use_power(self):  # Polymorphism (override method)
        return f"{self.name} soars through the sky at {self.flying_speed} km/h using {self.power}!"


# -------------------------------
# Activity 2: Polymorphism Challenge
# -------------------------------

class Vehicle:
    def move(self):
        raise NotImplementedError("Subclasses must implement this method")


class Car(Vehicle):
    def move(self):
        return "Driving 🚗"


class Plane(Vehicle):
    def move(self):
        return "Flying ✈️"


class Boat(Vehicle):
    def move(self):
        return "Sailing 🚤"


# -------------------------------
# Testing the Classes
# -------------------------------

if __name__ == "__main__":
    # Assignment 1
    hero1 = Superhero("Spider-Man", "Web-shooting", "Lagos")
    hero2 = FlyingSuperhero("Superman", "Super strength", "Abuja", 500)

    print(hero1.introduce())
    print(hero1.use_power())
    print(hero2.introduce())
    print(hero2.use_power())

    # Activity 2
    vehicles = [Car(), Plane(), Boat()]
    for v in vehicles:
        print(v.move())

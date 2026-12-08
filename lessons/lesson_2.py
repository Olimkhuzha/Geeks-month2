#parent class
class Car:
    def __init__(self, marka, color):
        # свойства объекта
        self.marka = marka
        self.color = color

    def drive_to(self, destination):
        print(f"The car {self.marka} is heading towards {destination}")

#child classes
class ElectroCar(Car):
    def __init__(self, marka, color, battery = 0):
        super().__init__(marka,color)
        self.battery = battery

    #redefinition of parent classes attribute
    def drive_to(self, destination):
        if self.battery > 10:
            self.battery -= 10
            print(f"The electrocar {self.marka} is heading towards {destination}")
        else:
            print(f"Battery is low. Can not go to {destination}")

    def charge_battery(self):
        print("Battery is charging...")
        self.battery = 100

class SportCar(Car):
    pass

tesla = ElectroCar("Tesla", "blue")
print(tesla.marka, tesla.color, tesla.battery)
tesla.charge_battery()
tesla.drive_to("Bishkek")

#polymorphism

car1 = Car("Mercedes", "black")
ferrari = SportCar("Ferrari", "red")

tesla.drive_to(destination = "Karakol")
car1.drive_to(destination = "Karakol")
ferrari.drive_to(destination = "Karakol")

vehicles = [tesla, car1, ferrari]

for v in vehicles:
    v.drive_to("Karakol")
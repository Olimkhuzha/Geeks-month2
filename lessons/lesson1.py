# class Car:
#     # методы:
#     # initialize - constructor
#     def __init__(self, marka, color):
#         # свойства объекта
#         self.marka = marka
#         self.color = color
#
#     def drive_to(self, destination):
#         print(f"The car {self.marka} is heading towards {destination}")
#
# car1 = Car("BMW", "black")
# car2 = Car("Audi", "silver")
#
# print(car1, car2)
# print(f"Car 1: {car1.marka}, {car1.color}")
# print(f"Car2 : {car2.marka}, {car2.color}")
#
# car2.drive_to("Токмок")
# car1.color = "white"
# car2.horse_power = 100 # It is not ok to do that, even if it works



class GameCharacter:
    def __init__(self, name, rarity, health, damage, energy):
        self.name = name
        self.rarity = rarity
        self.health = health
        self.damage = damage
        self.energy = energy

    def attack(self):
            self.energy -= 100

character1 = GameCharacter("Barbarian", "common", 1000, 200, 700)
character2 = GameCharacter("Archer", "rare", 700, 250, 500)
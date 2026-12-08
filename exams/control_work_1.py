class Animal:
    def __init__(self, name, age):
        self.__name = name
        self.__age = age

    @property
    def name(self):
        return self.__name

    @property
    def age(self):
        return self.__age

    @name.setter
    def name(self, new_name):
        self.__name = new_name

    @age.setter
    def age(self, new_age):
        self.__age = new_age

    def make_sound(self):
        print(f"{self.__name} makes a sound. ")


class Dog(Animal):
    def __init__(self, name, age):
        super().__init__(name, age)
        self.sound = "Woof!"

    def make_sound(self):
        print(f"{self.name} says {self.sound}")


class Cat(Animal):
    def __init__(self, name, age):
        super().__init__(name, age)
        self.sound = "Meow!"

    def make_sound(self):
        print(f"{self.name} says {self.sound}")

animal1 = Animal("Zebra", 9)
animal2 = Dog("Goofy", 94)
animal3 = Cat("Garfield", 48)

animals = [animal1, animal2, animal3]

for a in animals:
    a.make_sound()

animal2.name = "Scooby-Doo"
animal2.age = 7

print(f"{animal2.name}, {animal2.age}")
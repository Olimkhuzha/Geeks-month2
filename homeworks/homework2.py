class Person:
    def __init__(self, name, birth_date, occupation):
        self.name = name
        self.birth_date = birth_date
        self.occupation = occupation

    def introduce(self):
        print(f"Hi, my name is {self.name}. I was born in {self.birth_date}. I am {self.occupation}.")

class Classmate(Person):
    def __init__(self, name, birth_date, occupation, group_name):
        super().__init__(name, birth_date, occupation)
        self.group_name = group_name

    def introduce(self):
        print(f"Hi, my name is {self.name}. "
              f"I was born in {self.birth_date}. "
              f"I am {self.occupation}. "
              f"I am Harry's classmate. "
              f"I am in {self.group_name} group.")

class Friend(Person):
    def __init__(self, name, birth_date, occupation, hobby):
        super().__init__(name, birth_date, occupation)
        self.hobby = hobby

    def introduce(self):
        print(f"Hi, my name is {self.name}. "
              f"I was born in {self.birth_date}. "
              f"I am {self.occupation}. "
              f"I am Harry's friend. "
              f"My hobby is {self.hobby}.")

class BestFriend(Friend):
    def __init__(self, name, birth_date, occupation, hobby, shared_memory):
        super().__init__(name, birth_date, occupation, hobby)
        self.shared_memory = shared_memory

    def introduce(self):
        super().introduce()
        print(self.shared_memory)

harry = Person("Harry Potter", "31/07/1980", "The Boy Who Lived (and a professional rule breaker)")

classmate1 = Classmate("Hermione Granger", "19/09/1979", "a student who has read every book in the library", "Gryffindor")
classmate2 = Classmate("Neville Longbottom", "30/07/1980", "a professional plant whisperer", "Gryffindor")

friend1 = Friend("Rubeus Hagrid", "06/12/1928", "Keeper of Keys and Grounds at Hogwarts", "raising illegal dragons and baking rock-hard cakes")
friend2 = Friend("Luna Lovegood", "13/02/1981", "a part-time Nargle hunter", "reading The Quibbler upside down")

best_friend = BestFriend("Ron Weasley", "01/03/1980", "a professional chess player and eater", "Wizard's Chess", "Harry and I crashed a flying car into the Whomping Willow in second year.")

people = [harry, classmate1, classmate2, friend1, friend2, best_friend]

for p in people:
    p.introduce()
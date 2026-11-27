class Person:
    def __init__(self, name, birth_date, occupation, higher_education: bool):
        self.name = name
        self.birth_date = birth_date
        self.occupation = occupation
        self.higher_education = higher_education

    def introduce(self):
        education = "I have a higher education" if self.higher_education else "I don't have a higher education"
        print(f"Hi, my name is {self.name}. I was born in {self.birth_date}. I am {self.occupation}. {education}")

person1 = Person("Peter", "12/8/1981", "a factory worker", False)
person2 = Person("Rick", "04/11/1942", "an engineer", True)
person3 = Person("Morty", "28/03/2008", "a schoolboy", False)

people = [person1, person2, person3]

for p in people:
    print(f" {p.name}, {p.birth_date}, {p.occupation}, {p.higher_education}")
    p.introduce()
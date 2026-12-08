TRIP_COST = 20

class TransportCard:
    def __init__(self, owner):
        self.__owner = owner
        self.__balance = 0

    @property
    def owner(self):
        return self.__owner

    @property
    def balance(self):
        return self.__balance

    def add_money(self, amount):
        if amount <= 0:
            raise ValueError("The top-up amount must be positive.")
        self.__balance += amount

    def pay_for_trip(self):
        if self.__balance < TRIP_COST:
            raise ValueError("Insufficient funds.")
        self.__balance -= TRIP_COST

card1 = TransportCard("Rick")
card2 = TransportCard("Morty")

card1.add_money(100)

print(card1.owner)
print(card1.balance)

card1.pay_for_trip()
print(card1.balance)

try:
    card2.pay_for_trip()
except ValueError as error:
    print(error)

try:
    card1.add_money(-50)
except ValueError as error:
    print(error)

card2.add_money(50)
print(card2.balance)

card2.pay_for_trip()
print(card2.balance)

card1.pay_for_trip()
card2.pay_for_trip()

print(f"{card1.owner}'s balance: {card1.balance}.\n"
      f"{card2.owner}'s balance: {card2.balance}.")
# Encapsulation

# There are two levels of encapsulation: protected and private.
# For protected use one _ before attribute name, for private two__
# By default all attributes are public

class BankAccount:
    def __init__(self, name, balance, secret_code):
        self._name = name # protected
        self.__balance = balance # private
        self.__secret_code = None
        self.set_secret_code(secret_code)

    #getters
    def get_balance(self):
        return self.__balance

    def get_secret_code(self):
        return self.__secret_code

    #setters
    def set_secret_code(self, new_secret_code):
        if len(new_secret_code) < 6:
            raise ValueError("Secret code should be at least 6 symbols")
        self.__secret_code = new_secret_code

    # more common way to make a getter or a setter
    @property
    def secret_code(self):
        return self.__secret_code

    @secret_code.setter
    def secret_code(self, new_secret_code):
        if len(new_secret_code) < 6:
            raise ValueError("Secret code should be at least 6 symbols")
        self.__secret_code = new_secret_code


my_account = BankAccount("Olimkhuzha", 10000, "abcdef")

# #wrong way of accessing protected and private attributes
# my_account._name = "Abdulalim"
# print(my_account._name, my_account._BankAccount__balance)

#right way, using getters

print(my_account.get_balance())
print(my_account.get_secret_code())
my_account.set_secret_code("qwerty")
print(my_account.get_secret_code())

print(my_account.secret_code) #using common way

my_account.secret_code = "basketball"
print(my_account.secret_code)
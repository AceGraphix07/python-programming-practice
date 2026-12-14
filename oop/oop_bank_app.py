class BankAccount:
    def __init__(self, name, balance):
        if balance < 0:
            raise ValueError("Initial balance cannot be negative")

        self.name = name
        self.__balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Cannot deposit zero or negative amount")

        self.__balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Cannot withdraw zero or negative amount")

        if amount > self.__balance:
            raise ValueError("Insufficient account balance")

        self.__balance -= amount

    def display_balance(self):
        return f"{self.name}, your account balance is {self.__balance}"


# Testing
account = BankAccount("Collins", 5000)

account.deposit(2000)
account.withdraw(1500)

print(account.display_balance())
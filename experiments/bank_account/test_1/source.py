class BankAccount:
    def __init__(self, balance=0):
        if balance < 0:
            raise ValueError("Отрицательный баланс")

        self.balance = balance
        self.history = []

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Некорректная сумма")

        self.balance += amount
        self.history.append(("deposit", amount))

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Некорректная сумма")

        if amount > self.balance:
            raise ValueError("Недостаточно средств")

        self.balance -= amount
        self.history.append(("withdraw", amount))

    def transfer(self, target, amount):
        if target is self:
            raise ValueError("Перевод на собственный счёт")

        if amount <= 0:
            raise ValueError("Некорректная сумма")

        if amount > self.balance:
            raise ValueError("Недостаточно средств")

        self.balance -= amount
        target.balance += amount

        self.history.append(("transfer_out", amount))
        target.history.append(("transfer_in", amount))

    def get_balance(self):
        return self.balance

    def get_history(self):
        return self.history.copy()
class Bank:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print(f"{amount} has been deposited")
        print(f"the updated balance is : {self.balance}")
    
    def withdraw(self, amount):
        if (self.balance-amount)<0:
            print("not enough money in account")
        else:
            self.balance -= amount
            print(f"{amount} has been withdrawn")
            print(f"the updated balance is : {self.balance}")

class SavingsAccount(Bank):
    pass

    def withdraw(self, amount):
        fee = 5
        final = amount + fee
        super().withdraw(final)

info = SavingsAccount("Gaurav", 10000)

info.withdraw(5000)
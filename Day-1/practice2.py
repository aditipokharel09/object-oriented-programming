class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        # We use a double underscore to make balance 'Private'
        self.__balance = balance 

    # This is a 'Getter'
    @property
    def balance(self):
        return f"${self.__balance:,.2f}"

    # This is a 'Setter' - It allows us to add validation logic!
    @balance.setter
    def balance(self, amount):
        if amount < 0:
            print("Error: You can't have a negative balance!")
        else:
            self.__balance = amount

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Deposited {amount}. New balance: {self.balance}")

# Testing the Bank
acct = BankAccount("Alex", 1000)

print(acct.balance)       # Accesses the @property (Getter)
acct.deposit(500)         # Method update
acct.balance = -50        # Triggers the @balance.setter logic!
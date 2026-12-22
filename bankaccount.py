
class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self._balance = balance

    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, value):
        if value < 0:
            raise ValueError("موجودی نمی‌تواند منفی باشد")
        self._balance = value

    def deposit(self, amount):
        if amount < 0:
            raise ValueError("مبلغ واریزی منفی است")
        self._balance = self._balance + amount

    def withdraw(self, amount):
        if amount < 0:
            raise ValueError("مبلغ برداشت منفی است")
        if amount > self._balance:
            raise ValueError("موجودی کافی نیست")
        self._balance = self._balance - amount


account = BankAccount("Ali", 5000)
print(account.balance)      

account.deposit(2000)    
print(account.balance)        

account.withdraw(1000)      
print(account.balance)        

account.balance = -500
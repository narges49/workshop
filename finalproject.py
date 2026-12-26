#1

class BankAccount:

    def __init__(self, owner, balance, is_active=True):
        self.owner = owner          
        self._balance = balance         
        self._history = []              
        self.is_active = is_active      

    
    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, value):
        if self.is_active == False:
            raise ValueError("حساب مسدود است")
        if value < 0:
            raise ValueError("موجودی نمی‌تواند منفی باشد")
        self._balance = value

    
    def deposit(self, amount):
        if self.is_active == False:
            raise ValueError("حساب مسدود است")
        if amount <= 0:
            raise ValueError("مبلغ واریزی باید مثبت باشد")
        self._balance = self._balance + amount
        self._history.append("Deposit: " + str(amount))

    
    def withdraw(self, amount):
        if self.is_active == False:
            raise ValueError("حساب مسدود است")
        if amount <= 0:
            raise ValueError("مبلغ برداشت باید مثبت باشد")
        if amount > self._balance:
            raise ValueError("موجودی کافی نیست")
        self._balance = self._balance - amount
        self._history.append("Withdraw: " + str(amount))

    # 2

    @property
    def history(self):
        return self._history.copy()     

    def __len__(self):
        return len(self._history)

    def __getitem__(self, index):
        return self._history[index]

    # 3

    def __str__(self):
        return "حساب " + self.owner + " | موجودی: " + str(self._balance) + " تومان"

    def __repr__(self):
        return "BankAccount('" + self.owner + "', " + str(self._balance) + ")"

    def __eq__(self, other):
        return self._balance == other._balance

    def __lt__(self, other):
        return self._balance < other._balance

    def __gt__(self, other):
        return self._balance > other._balance

    def __add__(self, other):
        new_owner = self.owner + " & " + other.owner
        new_balance = self._balance + other._balance
        return BankAccount(new_owner, new_balance)

    def __iadd__(self, amount):
        self.deposit(amount)            
        return self

    # 4

    def close_account(self):
        self.is_active = False

    def __float__(self):
        return float(self._balance)

    def __bool__(self):
        if self.is_active == False:
            return False
        if self._balance == 0:
            return False
        return True


# تست
def main():
    
    account = BankAccount("Ali", 5000)
    print(account)

    
    account.deposit(2000)
    account.withdraw(1000)
    print("تاریخچه:", account.history)
    print("تعداد تراکنش‌ها:", len(account))
    print("تراکنش اول:", account[0])

    
    try:
        account.balance = -500
    except ValueError as e:
        print("خطا:", e)

    
    acc2 = BankAccount("Reza", 3000)

    
    print("برابری:", account == acc2)
    print("بزرگتر بودن:", account > acc2)

    
    acc3 = account + acc2
    print(acc3)

    
    account.close_account()
    try:
        account.deposit(500)
    except ValueError as e:
        print("خطا:", e)

    
    print("تبدیل به float:", float(account))
    if account:
        print("حساب فعال و دارای موجودی است")
    else:
        print("حساب غیرفعال است یا موجودی ندارد")


if __name__ == "__main__":
    main()
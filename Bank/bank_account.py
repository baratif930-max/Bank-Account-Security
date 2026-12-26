class BankAccount:
    def __init__(self,owner,balance):
        self.owner = owner
        self.is_active = True
        self.balance = balance
        self._history = []

    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, value):
        if not self.is_active:
            raise ValueError("حساب مسدود است")
        if value < 0:
            raise ValueError("موجودی نمیتواند منفی باشد")
        self._balance=value

    def deposit(self,amount):
        if amount <= 0:
            raise ValueError("مبلغ واریزی باید مثبت باشد")
        self.balance += amount
        self._history.append(f"Deposit: {amount}")

    def withdraw(self,amount):
        if amount <= 0:
            raise ValueError("مبلغ برداشتی باید مثبت باشد")
        if amount > self.balance:
            raise ValueError("موجودی کافی نیست")
        self.balance -= amount
        self._history.append(f"Withdraw: {amount}")

    @property
    def history(self):
        return self._history.copy()

    def __len__(self):
        return len(self._history)

    def __getitem__(self,index):
        return self._history[index]

    def __str__(self):
        return f"حساب {self.owner} | موجودی: {self.balance}"

    def __repr__(self):
        return f"BankAccount('{self.owner}',{self.balance})"

    def __eq__(self,other):
        return self.balance == other.balance

    def __lt__(self,other):
        return self.balance < other.balance

    def __add__(self,other):
        new_owner = self.owner + " & " + other.owner
        new_balance= self.balance + other.balance
        return BankAccount(new_owner , new_balance)

    def __iadd__(self,amount):
        self.deposit(amount)
        return self

    def close_account(self):
        self.is_active = False

    def __float__(self):
        return float(self.balance)

    def __bool__(self):
        return self.is_active and self.balance > 0
        #if not self.is_active:
        #    return False
        #if self.balance == 0:
        #   return False
        #return True


def main():
    account=BankAccount("Ali",5000)
    print(account)
    account.deposit(3000)
    account.withdraw(1000)
    print("تاریخچه تراکنش:",account.history)
    print("تعداد تراکنش:",len(account))
    try:
        account.balance= -500
    except ValueError as e:
        print("Error: ", e)

    acc2=BankAccount("Reza",3000)

    print("برابری:",account == acc2)
    print("بزرگتر:",account>acc2)

    acc3 = account + acc2
    print(acc3)

    account.close_account()
    try:
        account.deposit(700)
    except ValueError as e:
        print("Error: ", e)

    print(" موجودی به اعشاری: ", float(account))

    if account:
        print("حساب فعال و دارای موجودی است")
    else:
        print("حساب غیر فعال است یا موجودی ندارد")

if __name__ == "__main__":
    main()
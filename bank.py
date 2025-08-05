class Bank:
    amount = 0

    def __init__(self,amount):
        self.amount = amount
    def getBalance(self):
        print("Balance is " , self.amount)

    def withdraw(self,a):
        self.amount = self.amount - a
        print("Withdraw Amount is " , a)

    def deposite(self,a):
        self.amount = self.amount + a
        print("Deposite Amount is " , a)

tran1 = Bank(1000)
tran1.getBalance()
tran1.withdraw(500)
tran1.getBalance()
tran1.deposite(900)
tran1.getBalance()
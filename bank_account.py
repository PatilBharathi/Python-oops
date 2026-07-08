'''
1. Create a class Account

2. data members/attributes -
    id -  Auto increment and assignment
    bal - zero/min balance

3. objects - a1 = id=1, bal = 100
          - a2 = id=2, bal = 0

4. Functionality - deposit and withdraw
5. Inheritance 
    Account
        Savings
        Current
    
    The major difference between current account and savings is number of transactions.
    where should no_of_trans variable be created?
        in account? - transaction limit will be same for both sub classes
        respective child class? - parent class data members will not be able to access.

    To resolve this we have a method called super()
'''

class account:
    id_count=0

    def __init__(self, openbal=0):
        account.id_count += 1
        self.id = account.id_count
        self.__bal = openbal
        self.passbook = []
        self.numtrans = 0
        self.maxtrans = 2
    
    def __str__(self):
        return f"Account {self.id} has rs. {self.__bal}"

    def deposit(self, amount):
        if ((amount > 0) and (self.numtrans < self.maxtrans)):
            self.__bal += amount
            self.passbook.append(('credited',amount))
            self.numtrans += 1
        else:
            print("Amount should be greater than zero/maximum transaction limit reached")
    
    def withdraw(self, amount):
        if((self.__bal >= amount) and (amount > 0) and (self.numtrans < self.maxtrans)):
            self.__bal -= amount
            self.passbook.append(('Debited',amount))
        else:
            print("No balance to withdraw the required amount/maximum transaction limit reached")

'''a1 =  account(100)
print(a1)
a2 = account()
print(a2)
a1.deposit(100)
print(a1)
print(a1.passbook)
a1.withdraw(50)
print(a1)
print(a2)
a2.withdraw(50)
print(a2)
a1.deposit(-50)
print(a1)'''

class savings_acc(account):
    pass

class current_acc(account):
    def __init__(self, openbal = 0):
        super().__init__(openbal)
        self.maxtrans = 5

sacc1 =  savings_acc(100)
print(sacc1)
sacc1.__bal = 9876543210
print(sacc1)

'''sacc1 =  savings_acc(100)
print(sacc1)
sacc1.deposit(200)
print(sacc1)
sacc1.passbook
sacc1.deposit(200)
print(sacc1)
sacc1.deposit(200)
print(sacc1)

cacc1 =  current_acc()
print(cacc1)
cacc1.deposit(100)
print(cacc1)
cacc1.withdraw(50)
print(cacc1)
cacc1.deposit(100)
print(cacc1)'''



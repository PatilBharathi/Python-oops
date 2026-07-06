class BankAccount:
    def __init__(self,balance):
        self.balance = balance #public attribute 
    
    def deposit(self,amount):
        self.balance += amount
    
    def display(self):
        print("Balance:", self.balance)


acc1 = BankAccount(1000)
acc1.display()
acc1.deposit(500)
acc1.display()

#Encapsulation - it is a mechanism of wrapping the data(variables) and code acting on data(methods) together as a single unit. 

#In Encapsulation, the variables of a class will be hidden from other class and 
#can be accessed only through the methods of their current class

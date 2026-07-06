class car:
    def __init__(self,model,color,price):
        self.model =  model
        self.color = color
        self.__price = price

    def drive(self):
        print("Zoom zoom")

    def display(self):
        print(self.__price)
        print(self.color)

car1 =  car('sedan','black',1000000)
car1.display()

print(car1.color)
print(car1.__price)

#To avoid this, we need to protect our data.

#In order to perform the same, we have access modifiers in python

#Access modifiers
    #public
    #private
    #protected

#Public - Data members are accessible with in the class and outside of the class
#private - data members are accessible with in the class, but cant be accessed outside the class. 
#protected -  data memners are accessible only with in class and sub class


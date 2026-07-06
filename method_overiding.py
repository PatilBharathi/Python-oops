'''
If a method in superclass/parent class co-incides with sub class/child class, then the sub class
is said to override the superclass
'''

class vehicle: #parent/super class/base class
    def max_speed(self):
        print("max speed is 100km/hr")

class car(vehicle): #child /sub class
    def max_speed(self):
        print("max speed is 200km/hr")

c = car()
c.max_speed()
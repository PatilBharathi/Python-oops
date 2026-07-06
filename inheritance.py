'''what is inheritance

types - 
single
multiple
multilevel
hierarical
hybrid

what is inheritance - The process of inheriting the properties of the parent class into a child class'''

class vehicle: #parent class
    def vehicle_info(self):
        print("Inside of vehicle class")


class car(vehicle): #Child class
    def car_info(self):
        print("Inside of car class")


c = car()

print(c.vehicle_info())


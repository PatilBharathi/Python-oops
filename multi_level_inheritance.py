'''
A class inherits from parent class is called child class (derived class)

if we inherit from child class - then it is multi level 
'''

class grand_father:
    def grand_father_display(self):
        print("In GrandFather class")

class Father(grand_father):
    def Father_display(self):
        print("In Father class")

class son(Father):
    def son_display(self):
        print("In son class")

son1 = son()

son1.grand_father_display()
son1.Father_display()
son1.son_display()
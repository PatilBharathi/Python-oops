'''
Many child class's inherit from single parent class
'''

class parent:
    def fun1(self):
        print("in parent class")

class child1(parent):
    def child1_display(self):
        print("In child1 class")

class child2(parent):
    def child2_display(self):
        print("in child2 class")

class child3(parent):
    def child3_display(self):
        print("inside child3 class")

c1 = child1()
c2 = child2()
c3 = child3()

c1.fun1()
c1.child1_display()

c2.fun1()
c2.child2_display()

c3.fun1()
c3.child3_display()
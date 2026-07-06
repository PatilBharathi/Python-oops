'''
The method or attribute/data member is explored in the current class, if method is not present in the 
current class, then search moved to parent class and so on
'''
class A: 
    def process(self):
        print("in class A")
    
    def info(self):
        print("in class A, in info method")

class B(A):
    def process(self):
        print("in class B")

    def display(self):
        print("in class B, in display method")

class C(B):
    def process(self):
        print("in class C")
    

c = C()
c.process()
c.display()
c.info()
class student:
    
    def __init__(self,name,age,grade):
        self.name = name
        self.age = age
        self.grade = grade

    def display(self):
        print("student Name:",self.name)
        print("Student AGe:",self.age)
        print("Student Grade:",self.grade)


#creating objects
stu1 = student("John",18,"A")
stu2 = student("Emma",17,"B")

#print(stu1)
#print(stu2)

#print(stu1.name)
#print(stu1.age)
#print(stu1.grade)

#print(stu2.name)
#print(stu2.age)
#print(stu2.grade)
stu1.display()
stu2.display()
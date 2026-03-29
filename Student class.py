class Student():
   def __init__(self,name,age,grade):
       self.name=name
       self.age=age
       self.grade=grade
   def display(self):#method
       print(self.name)
       print(self.age)
       print(self.grade)
object_name=Student("Tanaka",14,9)#Where the constructor get invoked
object_name.display()#Don't call 'self' here
       
    

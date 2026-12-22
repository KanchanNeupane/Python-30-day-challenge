#inheritance mulitple classes related to each other hierachical
class Wizard:
    def __init__(self, name):
        if not name:
            raise ValueError("Missing name")
        self.name = name
        
    ...
 
    
class Student(Wizard):#here wizard is superclass of student class
    def __init__(self, name, house):
        super().__init__(name)
        self.house = house
        
    ...
  
    
class Professor(Wizard):
    def __init__(self,name,subject):
        super().__init__(name)
        self.subject = subject
        
    ...
    

wizard = Wizard("Albus")    
student = Student("Harry", "Gryffindor")
professor = Professor("Severus", "Defense Against the Dark Arts")